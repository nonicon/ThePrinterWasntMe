# The Printer Wasn't Me

[![make.fun competition](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/nonicon/ThePrinterWasntMe/rank.svg)](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/nonicon/ThePrinterWasntMe/reward.svg)](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

A one-line excuse from a long-suffering Wi-Fi router, entered in the
make.fun competition "The Funniest One-Line Excuse Your Wi-Fi Gave for
Dropping".

The router kept 38 devices online for 412 days, amber light blinking,
and got rebooted because the printer would not print. The printer.
Wasn't. Me.

## Running it

The program is standard-library-only Python. It writes the single
entry line to `entry.txt` in the output directory (`/output` under
the grader; set `MAKEFUN_OUTPUT_DIR` to run it locally):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
