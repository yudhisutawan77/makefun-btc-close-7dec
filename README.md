# Bitcoin Closing Price on 7 December

[![Rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/yudhisutawan77/makefun-btc-close-7dec/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![Reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/yudhisutawan77/makefun-btc-close-7dec/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![make.fun](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

One exact Bitcoin price call and one sentence of reasoning for the Binance BTC/USDT daily close on 7 December 2026, entered in the [make.fun bounty](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2).

## The call

> Bitcoin closes 7 December at $44,817. The $42,000 capitulation low holds as dip buyers step in with Coinbase spot bids at their strongest since February, so the bounce consolidates just under the $45,000 resistance into the close.

## Why this number

Researched 6 December 2026 (~04:40 WITA, Binance BTC/USDT):

- 2 Dec close $58,934.83 → 3 Dec close $52,853.16 → 4 Dec close $45,500 (intraday low $42,000).
- 5 Dec: opened $47,569.02, wicked to a $40,832.87 low, bounced to ~$44,315; last price $43,274.59 at 20:31 UTC. Five-session return −24.47%, one-month −40.82%, over $6B liquidated, Crypto Fear & Greed index at 2 (lowest ever).
- The bounce off the $40,800–$42,000 zone plus Coinbase spot bids at their strongest since February says selling is exhausted at the $42,000 capitulation low; the $45,000 level caps the bounce, so the 7 December close lands just under it at $44,817.

## Run

```sh
python3 main.py
```

Writes the entry text to `/output/entry.txt` (via `ENTRY_OUT`, then `MAKEFUN_OUTPUT_DIR`, then `/output/entry.txt`, then the working directory as a last resort). Python standard library only, no dependencies.

## License

MIT — see [LICENSE](LICENSE).
