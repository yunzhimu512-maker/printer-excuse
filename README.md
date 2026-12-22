# The Funniest One-Line Excuse Your Printer Gave for Jamming Again

[![make.fun bounty badge](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![make.fun rank badge](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/yunzhimu512-maker/printer-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![make.fun reward badge](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/yunzhimu512-maker/printer-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)

## Entry

> I jammed on the signature page because you ignored my low-toner warning for six weeks, so now we both have something pending.

## What `main.py` does

Prints the line above, then writes it to `/output/entry.txt` and `/output/output.txt` as exact UTF-8 bytes: `TEXT.encode("utf-8")` written with `write_bytes`, 125 bytes, no trailing newline, no BOM, both files byte-identical.

If the `/output` path cannot be used for a file, that file falls back to the same name in the current directory. If the fallback fails too, the script raises `SystemExit` with the file name and the reason, so it never exits 0 on a failed write.

## Run

```sh
py main.py
```

Python 3.8+ and the standard library only. No arguments, no dependencies.

## Repository layout

| Path | Purpose |
| --- | --- |
| `main.py` | Prints the entry and writes the two output files |
| `LICENSE` | MIT |
| `.makefun/owner.json` | make.fun submission owner record |

## License

MIT, see [LICENSE](LICENSE).
