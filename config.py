# config.py: all settings in one place.

BIG_MODEL = "openai/gpt-oss-120b"    # smarter, more expensive
SMALL_MODEL = "openai/gpt-oss-20b"   # faster, cheaper

# Price in US dollars per 1 million tokens: (input price, output price)
# Source: GroqCloud pricing, checked on 3 Dec 2026
PRICES = {
    BIG_MODEL:   (0.15, 0.60),
    SMALL_MODEL: (0.075, 0.30),
}

USD_TO_INR = 88.0   # 1 dollar = 88 rupees
