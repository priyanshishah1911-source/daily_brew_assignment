# app.py: "Where is my order?" tool for the Daily Brew support team.
# Run:  python wismo/app.py   then open http://127.0.0.1:5000
import os
import re
import sqlite3
from datetime import datetime, timedelta

from flask import Flask, render_template_string, request

app = Flask(__name__)
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "wismo.db")

# "Today" is fixed to match the generated data, so the flags are the same on every machine.
TODAY = datetime.fromisoformat(os.getenv("WISMO_TODAY", "2026-11-28T18:00:00"))

# The data has no ship date. Orders ship 1-2 days after ordering, so we assume ~1 day:
# "shipped more than 7 days ago" = created more than 8 days ago and still 'shipped'.
STUCK_CUTOFF = (TODAY - timedelta(days=8)).strftime("%Y-%m-%dT%H:%M:%S")


def db():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con


def is_stuck(order):
    return order is not None and order["status"] == "shipped" and order["created_at"] < STUCK_CUTOFF


def find_phone(con, query):
    """Accepts a phone number, an order ID or an AWB, and returns the customer's phone."""
    q = query.strip().upper().replace(" ", "")
    if re.fullmatch(r"(\+?91)?\d{10}", q):
        return q[-10:]
    row = con.execute("SELECT customer_phone FROM orders WHERE order_id = ? OR awb = ?", (q, q)).fetchone()
    return row["customer_phone"] if row else None


def suggest_reply(order):
    if order is None:
        return "Hi! Could you share your order ID so we can check it for you?"
    hi = f"Hi {order['customer_name'].split()[0]}, "
    status = order["status"]
    if status == "packed":
        return (hi + f"your order {order['order_id']} ({order['items']}) is packed and will ship within "
                "1-2 business days. We'll share the tracking link as soon as it leaves our warehouse.")
    if status == "shipped":
        reply = (hi + f"your order {order['order_id']} has shipped with {order['courier']} "
                 f"(AWB {order['awb']}). Delivery usually takes 3-7 business days.")
        if is_stuck(order):
            reply += (f" We're sorry it's taking longer than usual. We've raised it with {order['courier']} "
                      "and will update you within 24 hours.")
        return reply
    if status == "delivered":
        return (hi + f"{order['courier']} shows order {order['order_id']} as delivered to pin code "
                f"{order['pincode']}. Could you please check with family, neighbours or building security? "
                "If it's still missing, reply here and we'll raise a claim with the courier right away.")
    if status == "returned":
        return (hi + f"order {order['order_id']} was returned to us by {order['courier']}. We can reship it, "
                "or refund you to the original payment method within 5-7 business days. Which would you prefer?")
    return hi + f"your order {order['order_id']} is currently '{status}'. Our team will check and get back to you."


BASE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Daily Brew · Where is my order?</title>
<style>
  :root { --ink:#1f1a17; --muted:#6b625c; --line:#e4ddd6; --bg:#faf7f4; --card:#fff;
          --brand:#6b3e26; --warn-bg:#fdecea; --warn:#b3261e; --ok:#1e6b3a; }
  * { box-sizing:border-box; }
  body { margin:0; font:15px/1.5 system-ui, -apple-system, Segoe UI, sans-serif; color:var(--ink); background:var(--bg); }
  header { background:var(--brand); color:#fff; padding:14px 16px; }
  header b { font-size:17px; }
  nav { display:flex; gap:6px; flex-wrap:wrap; margin-top:8px; }
  nav a { color:#fff; text-decoration:none; padding:5px 12px; border-radius:999px; background:rgba(255,255,255,.12); }
  nav a.on { background:#fff; color:var(--brand); font-weight:600; }
  main { max-width:1000px; margin:0 auto; padding:16px; }
  h2 { font-size:18px; margin:18px 0 10px; }
  form { display:flex; gap:8px; }
  input[type=text] { flex:1; padding:10px 12px; border:1px solid var(--line); border-radius:8px; font-size:15px; }
  button { padding:9px 14px; border:0; border-radius:8px; background:var(--brand); color:#fff; font-size:14px; cursor:pointer; }
  .table-wrap { overflow-x:auto; background:var(--card); border:1px solid var(--line); border-radius:10px; }
  table { border-collapse:collapse; width:100%; min-width:640px; }
  th, td { text-align:left; padding:9px 12px; border-bottom:1px solid var(--line); font-size:14px; }
  th { color:var(--muted); font-weight:600; background:#f3eee9; }
  tr.flag td { background:var(--warn-bg); }
  .badge { display:inline-block; font-size:12px; font-weight:600; padding:2px 8px; border-radius:999px;
           background:var(--warn-bg); color:var(--warn); margin-left:6px; }
  .status { font-weight:600; }
  .card { background:var(--card); border:1px solid var(--line); border-radius:10px; padding:14px; margin:12px 0; }
  .meta { color:var(--muted); font-size:13px; }
  .msg { margin:8px 0; padding:8px 12px; background:#f3eee9; border-radius:8px; }
  textarea { width:100%; min-height:96px; padding:10px; border:1px solid var(--line); border-radius:8px; font:inherit; }
  .muted { color:var(--muted); }
  .copied { color:var(--ok); font-size:13px; margin-left:8px; }
</style></head>
<body>
<header><b>Daily Brew · Support</b> <span class="muted" style="color:#e9d9cc">· today = {{ today }}</span>
  <nav>
    <a href="/" class="{{ 'on' if page=='search' }}">Search</a>
    <a href="/tickets" class="{{ 'on' if page=='tickets' }}">Open tickets</a>
    <a href="/flags" class="{{ 'on' if page=='flags' }}">Flags</a>
  </nav>
</header>
<main>{{ body|safe }}</main>
<script>
function copyReply(id) {
  navigator.clipboard.writeText(document.getElementById('r' + id).value);
  document.getElementById('c' + id).textContent = 'Copied';
}
</script>
</body></html>"""

SEARCH = """
<form><input type="text" name="q" value="{{ q }}" placeholder="Phone, order ID or AWB (e.g. 9876500011, DB10231, DL883201)" autofocus>
<button>Search</button></form>
{% if q and not orders %}<p>No orders found for "{{ q }}".</p>{% endif %}
{% if orders %}
<h2>{{ orders[0].customer_name }} · {{ orders[0].customer_phone }} · {{ orders|length }} order{{ 's' if orders|length > 1 }}</h2>
<div class="table-wrap"><table>
<tr><th>Order</th><th>Date</th><th>Status</th><th>Courier / AWB</th><th>Items</th><th>Total ₹</th></tr>
{% for o in orders %}
<tr class="{{ 'flag' if stuck(o) }}"><td>{{ o.order_id }}</td><td>{{ o.created_at[:10] }}</td>
<td class="status">{{ o.status }}{% if stuck(o) %}<span class="badge">stuck &gt;7 days</span>{% endif %}</td>
<td>{{ o.courier }} {{ o.awb }}</td><td>{{ o.items }}</td><td>{{ o.total }}</td></tr>
{% endfor %}</table></div>
{% endif %}"""

TICKETS = """
<h2>Open tickets ({{ items|length }})</h2>
{% for it in items %}
<div class="card">
  <div><b>{{ it.t.ticket_id }}</b> <span class="meta">· {{ it.t.channel }} · {{ it.t.created_at[:16].replace('T', ' ') }} ·
  <a href="/?q={{ it.t.customer_phone }}">{{ it.t.customer_phone }}</a></span>
  {% if it.multi %}<span class="badge">{{ it.multi }} open tickets</span>{% endif %}
  {% if it.stuck %}<span class="badge">stuck in transit</span>{% endif %}</div>
  <div class="msg">“{{ it.t.message }}”</div>
  <div class="meta">Latest order: {% if it.o %}<b>{{ it.o.order_id }}</b> · <span class="status">{{ it.o.status }}</span> ·
  {{ it.o.items }} · {{ it.o.created_at[:10] }}{% else %}none found{% endif %}</div>
  <p class="meta" style="margin:10px 0 4px">Suggested reply (edit before sending):</p>
  <textarea id="r{{ loop.index }}">{{ it.reply }}</textarea>
  <button onclick="copyReply({{ loop.index }})">Copy reply</button><span class="copied" id="c{{ loop.index }}"></span>
</div>
{% endfor %}"""

FLAGS = """
<h2>Shipped more than 7 days ago, still not delivered ({{ stuck|length }})</h2>
<p class="meta">Assumption: orders ship about 1 day after they are placed, so these were placed more than 8 days ago.</p>
<div class="table-wrap"><table>
<tr><th>Order</th><th>Placed</th><th>Days since</th><th>Courier / AWB</th><th>Customer</th></tr>
{% for o in stuck %}
<tr class="flag"><td><a href="/?q={{ o.order_id }}">{{ o.order_id }}</a></td><td>{{ o.created_at[:10] }}</td>
<td>{{ days(o) }}</td><td>{{ o.courier }} {{ o.awb }}</td><td>{{ o.customer_name }}</td></tr>
{% endfor %}</table></div>
<h2>Customers with more than 1 open ticket ({{ multi|length }})</h2>
<div class="table-wrap"><table>
<tr><th>Phone</th><th>Name</th><th>Open tickets</th></tr>
{% for m in multi %}
<tr><td><a href="/?q={{ m.customer_phone }}">{{ m.customer_phone }}</a></td><td>{{ m.customer_name or '' }}</td><td>{{ m.n }}</td></tr>
{% endfor %}</table></div>"""


def page(name, template, **data):
    body = render_template_string(template, **data)
    return render_template_string(BASE, body=body, page=name, today=TODAY.strftime("%d %b %Y"))


@app.route("/")
def search():
    q, orders = request.args.get("q", ""), []
    if q:
        con = db()
        phone = find_phone(con, q)
        if phone:
            orders = con.execute("SELECT * FROM orders WHERE customer_phone = ? ORDER BY created_at DESC",
                                 (phone,)).fetchall()
    return page("search", SEARCH, q=q, orders=orders, stuck=is_stuck)


@app.route("/tickets")
def tickets():
    con = db()
    open_counts = {r["customer_phone"]: r["n"] for r in con.execute(
        "SELECT customer_phone, COUNT(*) AS n FROM tickets WHERE status = 'open' GROUP BY customer_phone")}
    items = []
    for t in con.execute("SELECT * FROM tickets WHERE status = 'open' ORDER BY created_at DESC").fetchall():
        # Latest order placed BEFORE the ticket (an order placed after the complaint is not what they mean).
        order = con.execute("SELECT * FROM orders WHERE customer_phone = ? AND created_at <= ? "
                            "ORDER BY created_at DESC LIMIT 1", (t["customer_phone"], t["created_at"])).fetchone()
        n = open_counts.get(t["customer_phone"], 0)
        items.append({"t": t, "o": order, "reply": suggest_reply(order),
                      "multi": n if n > 1 else 0, "stuck": is_stuck(order)})
    return page("tickets", TICKETS, items=items)


@app.route("/flags")
def flags():
    con = db()
    stuck = con.execute("SELECT * FROM orders WHERE status = 'shipped' AND created_at < ? ORDER BY created_at",
                        (STUCK_CUTOFF,)).fetchall()
    multi = con.execute("""
        SELECT t.customer_phone, COUNT(*) AS n,
               (SELECT customer_name FROM orders o WHERE o.customer_phone = t.customer_phone LIMIT 1) AS customer_name
        FROM tickets t WHERE t.status = 'open'
        GROUP BY t.customer_phone HAVING COUNT(*) > 1 ORDER BY n DESC""").fetchall()

    def days(order):
        return (TODAY - datetime.fromisoformat(order["created_at"])).days

    return page("flags", FLAGS, stuck=stuck, multi=multi, days=days)


if __name__ == "__main__":
    app.run(debug=True)
