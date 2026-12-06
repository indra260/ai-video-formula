# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![Bounty](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/indra260/ai-video-formula/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/indra260/ai-video-formula/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

LOCK-3: a compact, repeatable formula for AI animation video that another
creator could rerun tomorrow and get the same character, the same sound and
the same look in every scene. Built for the [make.fun bounty](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804) — a
deterministic Python program that writes the formula to `/output/entry.txt`.

## The formula

A copy-paste prompt template, a 7-step workflow (Kling 2.1 + ElevenLabs +
CapCut), and three locks pinned to fixed numbers: character (4-angle sheet +
seed 424242 + reference image in every scene), sound (one voice per
character, rain −18 dB, piano 72 BPM C major, meow −12 dB), and quality
(9:16, 720×1280, 24 fps, Pixar-style 3D, motion 4/10, CFG 7). Applied
scene by scene to "Milo the Orange Cat and the Rain Lantern", with a
last-frame carry-over rule between scenes.

## Run it

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt` (998 characters, within the
1–1000 gate). No network, no input, no randomness — the text is baked into
`main.py` and byte-identical on every run.

## License

MIT — see [LICENSE](LICENSE).
