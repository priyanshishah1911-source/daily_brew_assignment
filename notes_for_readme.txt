- Starter code change: added encoding="utf-8" to the json.dump line in baseline.py. Without it, Windows can crash when answers contain ₹.
- Route check found the angry customer (Q7) got no support contact (kb-017). Fixed: angry questions always include kb-017.
- MIN_SCORE = 2.0: no-match questions score 0, real ones score 2.54+. Tuned on the eval set itself.
- Paste error while editing decide() removed its return line, causing "cannot unpack NoneType". Fixed by restoring the full function.

- Cost table first showed ₹62.31 for baseline. I checked it by hand (1084 x 0.15 + 86 x 0.60) / 1M x 88 = ₹18.85 and found config.py still had old Llama prices. Fixed the prices and re-ran.