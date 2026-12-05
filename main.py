import os

CALL = (
    "$44,100. After the $3.8B long-liquidation flush, BTC is pinned between the $41,690 "
    "capitulation low and $44,500 broken support; with daily RSI near 12 and no ETF flows "
    "until Monday, weekend drift should retest the $44,000 round number by the 00:00 UTC close."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
entry_path = os.path.join(out_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
    f.write(CALL)
