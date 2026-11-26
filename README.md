[![make.fun · u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363](https://make.fun/badge/u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363.svg)](https://make.fun/bounty/u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363?utm_source=github&utm_medium=readme&utm_campaign=u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363)
[![rank](https://make.fun/badge/u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363/intan151/makefun-nostalgic-childhood-01/rank.svg)](https://make.fun/bounty/u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363)
[![reward](https://make.fun/badge/u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363/intan151/makefun-nostalgic-childhood-01/reward.svg)](https://make.fun/bounty/u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363?utm_source=github&utm_medium=readme&utm_campaign=u-shino-make-the-ai-judge-feel-nostalgic-a-childhood-625d3363)

# Make the AI Judge Feel Nostalgic: A Childhood Memory

A deterministic Python entry for the make.fun competition "Make the AI Judge Feel Nostalgic: A Childhood Memory". It writes one single-sentence childhood memory (200 characters) to `/output/entry.txt`.

> Every rainy afternoon my grandmother lifted the lid off the rice pot, and the steam fogged her glasses as she scraped the crispy bottom into my bowl, pretending she had not saved the best part for me.

## Why this line

- **A real memory, not a greeting card:** rain, steam, fogged glasses, and the crispy bottom of the rice — small honest details that could only come from someone who was there.
- **Grounded in place, time, and sensation:** a grandmother's kitchen on a rainy afternoon, the smell and heat of fresh rice.
- **A warm ache that lingers:** she saved the best part and pretended she had not — love shown quietly, remembered years later.
- **Every word earns its place:** one clean sentence, 200 characters, no filler.

## How it works

`main.py` (Python 3 standard library only, no network, no randomness) validates the line (1–280 characters, a single line) and writes it to `/output/entry.txt`, then re-reads the file to confirm it holds exactly the validated line. Run it with `python3 main.py`.

## License

MIT — see [LICENSE](LICENSE).
