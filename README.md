# AI Stocks or Bitcoin: One Line, One Year Out

make.fun entry for `u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b`.

## The line

> Bitcoin has a 21 million coin cap and no revenue; AI stocks have customers paying every quarter — over the next 12 months, AI stocks win: cash flow beats scarcity.

163 characters. It names both sides, commits to AI stocks outperforming
over the next 12 months, and gives a crisp reason: quarterly cash flow
compounds, while a fixed-supply asset with no revenue only re-prices.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes the
line verbatim to `/output/entry.txt`, creating `/output` if needed.
The output is deterministic — every run writes the exact same bytes,
with no trailing newline.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
