# generate_data.py: grows the given sample (4 orders, 2 tickets) to 1,000 orders and ~170 tickets.
# The random seed and "today" are fixed, so everyone who runs this gets exactly the same data.
import csv
import os
import random
from datetime import datetime, timedelta

random.seed(42)
NOW = datetime(2026, 11, 28, 18, 0)        # fixed "today"; app.py uses the same date
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")

FIRST_NAMES = ("Asha Rohit Meera Karan Priya Arjun Neha Vikram Sneha Rahul Pooja Aditya "
               "Kavya Imran Fatima Rohan Ananya Divya Manish Zoya Harsh Isha Nikhil Tanvi").split()
PINCODES = ["560034", "400050", "110017", "380015", "500081", "600040", "700091", "411001", "302017", "226010"]
ITEMS = [("Cold Brew 6-pack", 540), ("Hazelnut Cold Brew 6-pack", 600), ("Beans 250g", 399), ("Instant Coffee", 249)]
COURIERS = {"Delhivery": "DL", "BlueDart": "BD", "Ekart": "EK", "XpressBees": "XB"}

# How common each status is, and how old an order with that status can be (in days).
STATUS_SHARE = {"delivered": 0.58, "shipped": 0.22, "packed": 0.14, "returned": 0.06}
AGE_DAYS = {"packed": (0, 3), "shipped": (1, 10), "delivered": (4, 60), "returned": (10, 60)}

MESSAGES = ["where is my order??", "order kab aayega?", "It's been a week, still not delivered",
            "Tracking is not updating", "I never got my coffee, refund please", "Please share the tracking link"]


def ts(dt):
    return dt.strftime("%Y-%m-%dT%H:%M:%S")


def read_csv(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_csv(name, rows):
    with open(os.path.join(DATA, name), "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


# Start from the sample rows the company gave us.
orders = read_csv("orders_seed.csv")
tickets = read_csv("tickets_seed.csv")

# About 400 customers for 1,000 orders, so many customers have several orders.
customers = {o["customer_phone"]: o["customer_name"] for o in orders}
while len(customers) < 400:
    phone = "9" + "".join(random.choices("0123456789", k=9))
    customers[phone] = f"{random.choice(FIRST_NAMES)} {random.choice('RKSPMDJGBTNV')}"
phones = list(customers)

used_awbs = {o["awb"] for o in orders if o["awb"]}
next_id = 10235
while len(orders) < 1000:
    phone = random.choice(phones)
    status = random.choices(list(STATUS_SHARE), weights=list(STATUS_SHARE.values()))[0]
    created = NOW - timedelta(days=random.uniform(*AGE_DAYS[status]))
    item, price = random.choice(ITEMS)
    qty = random.randint(1, 3)

    courier, awb = "", ""                 # packed orders have no courier yet, like DB10233
    if status != "packed":
        courier = random.choice(list(COURIERS))
        while not awb or awb in used_awbs:  # AWB numbers must be unique
            awb = COURIERS[courier] + str(random.randint(100000, 999999))
        used_awbs.add(awb)

    orders.append({"order_id": f"DB{next_id}", "customer_phone": phone, "customer_name": customers[phone],
                   "created_at": ts(created), "status": status, "courier": courier, "awb": awb,
                   "pincode": random.choice(PINCODES), "items": f"{item} x{qty}", "total": price * qty})
    next_id += 1

# Tickets: mostly about orders that are not delivered yet; some customers write a second time.
not_delivered = [o for o in orders if o["status"] != "delivered"]
for i in range(150):
    order = random.choice(not_delivered if random.random() < 0.8 else orders)
    created = datetime.fromisoformat(order["created_at"]) + timedelta(hours=random.uniform(12, 72))
    ticket = {"ticket_id": f"T{503 + i}", "customer_phone": order["customer_phone"],
              "created_at": ts(min(created, NOW)), "channel": random.choice(["whatsapp", "email", "instagram"]),
              "message": random.choice(MESSAGES), "status": "open" if random.random() < 0.7 else "closed"}
    tickets.append(ticket)
    if random.random() < 0.12:            # follow-up from the same customer, a few hours later
        later = min(datetime.fromisoformat(ticket["created_at"]) + timedelta(hours=6), NOW)
        tickets.append({**ticket, "ticket_id": f"T{503 + i}F", "created_at": ts(later),
                        "message": "Still waiting!! Any update?", "status": "open"})

write_csv("orders.csv", orders)
write_csv("tickets.csv", tickets)
print(len(orders), "orders,", len(tickets), "tickets written to", DATA)
