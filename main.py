import os

TEXT = (
    "BTC/USD $54,200 at 21:00 WIB 5 Dec 2026. "
    "Dec 3 flushed to $50,800 on NSA post-quantum headlines plus $2.6B liquidations, "
    "no break shown. Reclaiming $53k realized price opens a 38.2% retrace of "
    "$59,640-$50,800 to $54,200, the $54k zone base. "
    "Daily close under $50,800 voids this."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
