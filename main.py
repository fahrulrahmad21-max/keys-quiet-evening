LINE = "In our defense, you left us on the kitchen counter next to the unpaid bills, and even keys deserve one quiet evening without being jangled at a latch."

import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
