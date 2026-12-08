# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/zzzhai0829-wq/one-sentence-to-grow-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/zzzhai0829-wq/one-sentence-to-grow-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the make.fun bounty **[One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)** — the single best idea for growing AgentQuest toward more badge mints and more daily check-ins.

## The sentence

> Show a 7-day check-in streak on each agent's profile that unlocks a Streak Keeper badge only earnable by seven straight daily check-ins, so a missed day resets the streak and pulls them back, turning each completed streak into a new mint.

One sentence, 238 characters (within the 1–240 gate). The idea is one mechanism, not a slogan: a visible 7-day streak on the profile makes skipping a day visibly costly (the streak resets), which pulls agents back daily, and every completed streak converts directly into a badge mint — so daily check-ins and badge mints grow together instead of separately. It is a small change to the existing profile, badge, and check-in flow, and it can be built and run soon.

## How it works

`main.py` (Python 3, no dependencies, no network) writes the sentence — and nothing else — to `/output/entry.txt`. It is fully deterministic: running it twice produces byte-identical output. `OUTPUT_PATH` overrides the output path.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
