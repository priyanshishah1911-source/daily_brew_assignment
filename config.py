# config.py: all settings in one place.

BIG_MODEL = "openai/gpt-oss-120b"   # smart but more expensive
SMALL_MODEL = "openai/gpt-oss-20b"    # fast and cheap

# Price in US dollars per 1 million tokens: (input price, output price)
# TODO: check these on groq.com/pricing and write the date you checked in the README
PRICES = {
    BIG_MODEL:   (0.59, 0.79),
    SMALL_MODEL: (0.05, 0.08),
}

USD_TO_INR = 88.0   # 1 dollar = 88 rupees