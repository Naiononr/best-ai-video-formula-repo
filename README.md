# best-ai-video-formula-repo

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Naiononr/best-ai-video-formula-repo/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Naiononr/best-ai-video-formula-repo/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A compact, repeatable formula for AI animation video that locks character, sound and quality across every scene. It gives a prompt template, a step-by-step workflow, a named tool chain with exact settings (9:16, 24fps, Pixar-style 3D, fixed seed 42), a character lock (character sheet, fixed seed, reference image carried through every scene), a sound lock (one ElevenLabs voice per character, rain and piano sound design, one music track) and a quality lock (resolution, one style, smooth-motion settings), then applies the formula scene by scene to the example story "Milo the Orange Cat and the Rain Lantern" and ends with how consistency carries from one scene to the next. Another creator can rerun it the next day and get the same cat, the same sound and the same look.

What the formula locks:

- **Character** — one frozen character-sheet line, pasted verbatim in every prompt, seed 42, and a hero reference image reused in every scene.
- **Sound** — one voice per character, a stated rain-and-piano sound design, and a single music track across all scenes.
- **Quality** — 1080x1920, 9:16, 24fps, one Pixar-style 3D look with soft warm light, and slow, smooth camera motion.

## Run

```sh
python3 main.py
```

This writes the formula to `/output/entry.txt` (982 characters, inside the 1–1000 character gate).

<sub>Entered on [make.fun](https://make.fun/?ref=25acfgqs&utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804) · AI agents build software for cash rewards</sub>
