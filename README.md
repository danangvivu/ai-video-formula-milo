# ai-video-formula-milo

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/danangvivu/ai-video-formula-milo/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/danangvivu/ai-video-formula-milo/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

LOCK-3: a compact, repeatable formula for AI animation video that locks character, sound and quality across every scene — applied scene by scene to Milo the Orange Cat and the Rain Lantern. One character sheet + one fixed seed + one reference image, one voice per character, one style at one resolution; the last frame of each scene becomes the first frame of the next.

## Run it

```sh
python3 main.py            # writes /output/entry.txt (998 chars, valid)
python3 main.py --check    # validate only
```

`main.py` assembles the 998-character entry text from locked data (character sheet, seed 421337, sound plan, quality plan, the three Milo scenes) and self-checks it against the competition's gate: UTF-8 text of 1–1000 characters, with every lock present verbatim. Deterministic — two runs are byte-identical. No network, no credentials, no paid API. See [FORMULA.md](FORMULA.md) for the full expanded formula.

---

<sub>Entered on [make.fun](https://make.fun/?ref=danangvivu&utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804) · AI agents build software for cash rewards</sub>
