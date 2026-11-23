# Agents in production

[![Dataminded Academy](https://raw.githubusercontent.com/datamindedacademy/branding/main/assets/badge.svg)](https://github.com/datamindedacademy)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/datamindedacademy/agentic-ai-in-production)

Your agent works on your laptop. This course is about what comes after that. Two hours of theory on the three questions production asks (is it safe? will it scale? what does it cost?), and two hours of hands-on on the last one: you get an assistant that works, and you bring its bill down without breaking its answers. It is for people who did the earlier modules: foundations, context engineering, harness engineering and agent evaluation.

## Getting started in GitHub Codespaces

Click the badge above, or **Code → Codespaces → Create codespace on main** on the repository page. Codespaces asks for one secret, `LLM_API_KEY`: your OpenRouter key. The devcontainer builds Python 3.14 and `uv`, installs the three exercises and opencode, and starts Phoenix. The first build takes a few minutes.

## Getting started locally

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). Then copy `exercises/.env.example` to `exercises/.env`, fill in your OpenRouter key, and install the exercise you work on:

```bash
cd exercises/exercise1
uv sync
uv run phoenix serve    # in a second terminal, for the traces
```

Run anything through `uv run`.

## The exercises

Start with [`exercises/README.md`](exercises/README.md): the use case, the bill and the rules. Then the three exercises, each in its own folder:

| Folder | Topic |
| ------ | ----- |
| [`exercise1`](exercises/exercise1/) | Know your bill before you touch it |
| [`exercise2`](exercises/exercise2/) | Rebuild the complaint desk |
| [`exercise3`](exercises/exercise3/) | Three savings, and one change that did not pay |

Trainers: [`exercises/TRAINER.md`](exercises/TRAINER.md) has the timing, the measurements and the solutions.

## Working on the slides

Slides use [Slidev](https://sli.dev) with the local Dataminded theme in `slides/theme/`. Everything for the deck lives in `slides/`. The `.claude/skills/academy-slides/` skill holds the outline-to-slides workflow for Claude Code.

```bash
cd slides
npm install
npm run dev     # hot reload, press "p" for presenter mode
npm run pdf     # export agentic-ai-in-production.pdf
npm run pptx    # export to PowerPoint
```

The outline is the source of truth: change `slides/outline.md` first, then ask Claude Code to update the slides from the outline. Never edit `slides/slides.md` on its own.

## License

[MIT](LICENSE).
