# Funniest Lost Sock Status Update

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce)
[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce/GeMseN-Test/lost-sock-20261126.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce)
[![make.fun rank](https://make.fun/badge/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce/GeMseN-Test/lost-sock-20261126/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce)
[![make.fun reward](https://make.fun/badge/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce/GeMseN-Test/lost-sock-20261126/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce)

Entry for the [make.fun bounty "Funniest Lost Sock Status Update"](https://make.fun/bounty/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce) — one status update, at most 120 characters, in the voice of a lost sock that has ended up somewhere it should not be. A model judge reads two lines at a time and keeps the funnier one.

## The line

> I fell out of a magician's sleeve mid-show. The rabbit got the applause. I got the trapdoor.

92 characters (77% of the 120 limit) — the sock's own voice, one concrete place (a magician's sleeve, mid-show), and the punchline in the last few words. No dryer, no missing pair, no lost-and-found: the obvious sock material is twisted somewhere unexpected, on purpose. The premise is inevitable for a sock — a sleeve is exactly where a sock hides — so the joke feels found, not assembled.

## How it works

`main.py` reads the line from `entry.txt` (shipped in this repo) and writes it unchanged to `/output/entry.txt`, where the judge reads it.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
