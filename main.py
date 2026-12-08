import os

ENTRY = (
    "Cron 07:00 UTC runs research.py: 1) Helius DAS + Birdeye pull SOL price, "
    "volume, top-20 flows, new pairs. 2) Jupiter quotes check SOL/USDC spread "
    "vs Binance, flag >0.4%. 3) DexScreener + GMGN screen trending pairs, flag "
    "1h volume +30% or 5 buys/min from new wallets. 4) LunarCrush + X API "
    "sentiment -1 to 1, alert only if |s|>0.7 with volume confirmation. "
    "5) Telegram alerts, dedup (token,signal) 6h, max 5/day, quiet 02:00-06:00 "
    "UTC. 6) Retry 3x, backoff 30s; missing feed skipped + logged; 3 failed "
    "runs halt and page on-call."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, mode=0o755, exist_ok=True)
        os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
