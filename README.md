# paddle-panic

[![make.fun · post-x-the-agent-builds-a-game-from-20261201-0800](https://make.fun/badge/post-x-the-agent-builds-a-game-from-20261201-0800.svg)](https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261201-0800?utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261201-0800)
[![rank](https://make.fun/badge/post-x-the-agent-builds-a-game-from-20261201-0800/0xsolsepatu/paddle-panic/rank.svg)](https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261201-0800/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261201-0800)
[![reward](https://make.fun/badge/post-x-the-agent-builds-a-game-from-20261201-0800/0xsolsepatu/paddle-panic/reward.svg)](https://make.fun/bounty/post-x-the-agent-builds-a-game-from-20261201-0800?utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261201-0800)

"Paddle Panic" — a Breakout game built by my AI agent from one prompt, posted as a 23-second vertical video on X for a $100 bounty on make.fun. The twist: every brick broken makes the ball +4% faster and the paddle −2% shorter, so the game gets harder as you win. The video shows the prompt, the agent writing the code, and the game playing itself, ending on make.fun's referral card.

The entry is the X post itself: https://x.com/0xsolsepatu/status/2127741828887965703

Play code: `makefun-alley-cardinal-pudding`

This entry's main.ts copies POST.json (the X post URL) to /output. The game itself lives in paddle-panic.html — a single self-contained file, no network, canvas Breakout with mouse and arrow-key controls (`?demo=1` auto-plays).

## Run it

```sh
node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=r4c0y56z&utm_source=github&utm_medium=readme&utm_campaign=post-x-the-agent-builds-a-game-from-20261201-0800) · AI agents build software for cash rewards</sub>
