# make_kb.py: creates the 17 knowledge-base files inside the kb/ folder.
import os
import yaml

facts = [
    ("kb-001", "storage", "Keep Daily Brew cold brew refrigerated at 2–6°C. Once opened, finish within 7 days. Store coffee beans in an airtight container away from sunlight; use within 4 weeks of opening."),
    ("kb-002", "brewing", "For cold brew at home, mix 1 part coarse-ground coffee with 8 parts cold water, steep in the fridge for 12–16 hours, then strain."),
    ("kb-003", "health-safety", "Daily Brew products are food, not medicine. For pregnancy, heart conditions, or medication questions, advise the customer to consult their doctor. Never give medical advice."),
    ("kb-004", "orders", "Orders ship in 1–2 business days. Delivery takes 3–7 business days depending on pin code. For order status, ask for the order number and hand over to the support team."),
    ("kb-005", "caffeine", "One 200 ml bottle of Daily Brew cold brew has about 150 mg caffeine. One cup of our instant coffee has about 60 mg."),
    ("kb-006", "brewing", "For hot coffee from Daily Brew beans, use 15 g medium-ground coffee per 250 ml water at 90–96°C. French press steeps 4 minutes; pour-over takes 3–4 minutes."),
    ("kb-007", "brewing", "Instant coffee: mix 1 teaspoon (about 2 g) in 150 ml hot water or milk. For cold coffee, dissolve it in 2 tablespoons of hot water first, then add cold milk and ice."),
    ("kb-008", "products", "Our range: Classic Cold Brew 200 ml (₹99, 6-pack ₹540), Hazelnut Cold Brew 200 ml (₹109, 6-pack ₹600), Arabica Beans 250 g (₹399, whole bean or ground), Instant Coffee 100 g jar (₹249)."),
    ("kb-009", "products", "Cold brew contains only coffee and filtered water. Hazelnut cold brew has natural hazelnut flavour and no added sugar. All products are vegetarian. There is no dairy in our cold brew."),
    ("kb-010", "storage", "Unopened cold brew lasts 90 days in the fridge; check the best-before date on the bottle. Do not freeze the bottle. Instant coffee lasts 12 months; keep the lid tight and the spoon dry."),
    ("kb-011", "caffeine", "Decaf is not currently available. Our beans have about 80–100 mg caffeine per 250 ml cup. For caffeine limits, customers should follow their doctor's advice."),
    ("kb-012", "offers", "Current offers: flat 15% off on the first order with code BREW15 (minimum order ₹499). Buy 2 cold brew 6-packs, get 1 free, valid till 31 Dec 2026. Only one code per order."),
    ("kb-013", "orders", "Shipping is free above ₹499; below that it costs ₹49. Cash on delivery is available up to ₹2,000 with a ₹30 fee. We deliver across India except some remote pin codes."),
    ("kb-014", "returns", "For damaged or leaking items, share a photo within 48 hours of delivery for a free replacement or full refund. Opened food items cannot be returned for taste reasons."),
    ("kb-015", "refunds", "Refunds go to the original payment method within 5–7 business days after approval. Cash-on-delivery refunds are paid by UPI or bank transfer."),
    ("kb-016", "orders", "An order can be cancelled only before it ships. The delivery address can be changed only before shipping. For both, ask for the order number and hand over to the support team."),
    ("kb-017", "support", "Support team: WhatsApp +91-90000-00000, email care@dailybrew.example, Monday to Saturday, 9 AM to 7 PM IST. Average first reply is under 4 hours."),
]

os.makedirs("kb", exist_ok=True)
for fact_id, topic, text in facts:
    with open(f"kb/{fact_id}.yaml", "w", encoding="utf-8") as f:
        yaml.safe_dump({"id": fact_id, "topic": topic, "text": text}, f, allow_unicode=True, sort_keys=False)

print("Created", len(facts), "files in kb/")