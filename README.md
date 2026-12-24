# Vhargh'zu

**The voice of what is kept inside** — a poetic constructed language for feelings and the inner world. Soft-spoken and melodic, somewhere between Tolkien's Elvish and High Valyrian, built to say the things usually left unspoken.

📖 **Read it: https://g3rtg3rt.github.io/vharghzu/**

Vhargh'zu is led by its poems: each new poem shows which words are still missing, and the language grows to meet it.

---

## What's here

| Path | What it is |
|---|---|
| **[The website](https://g3rtg3rt.github.io/vharghzu/)** | Overview, full lexicon, one-page primer, glossary, and a line-by-line read-along. |
| `content/` | The source of truth in Markdown: `LEXICON.md`, `PRIMER.md`, `GLOSSARY.md`, `READALONG.md`, the `check_lexicon.py` validator, and `SKILL.md`. |
| `skill/vharghzu/` | The Claude Code skill (self-contained: the lexicon, aids, validator and method). |
| `docs/` | The generated website (GitHub Pages serves this folder). |
| `build.py` | Regenerates `docs/` and `skill/` from `content/`. |
| `install.sh` / `install.ps1` | Install the skill into Claude Code. |

## The ideas it's built on

- **a is held, e is moving** — one vowel carries keeping vs. giving, remembering vs. letting go, a love that burns in silence vs. one that reaches out.
- **The Self holds three hearts and three brains.** Only hearts carry the mark `'G`.
- **There is no "I"** — things happen *within a Self* (`na yukin`).
- **No adjectives** (the image follows the thing), **no "who/that"** (an action follows the thing), **no tenses** (three verbs set the time), and **questions open with `veri`**, the open hand.
- **The loves all end in `-ael`**, "you, held."

See the [primer](https://g3rtg3rt.github.io/vharghzu/primer.html) for the whole grammar on one page.

## Install as a Claude Code skill

The skill lets Claude read, translate into, and compose Vhargh'zu with you — following the language's own method (build from existing roots, offer a draft and a back-translation, ask about the choices the language forces, and validate before saving).

```bash
git clone https://github.com/g3rtg3rt/vharghzu.git
cd vharghzu
./install.sh          # macOS / Linux / Git Bash
```

On Windows PowerShell:

```powershell
git clone https://github.com/g3rtg3rt/vharghzu.git
cd vharghzu
powershell -ExecutionPolicy Bypass -File install.ps1
```

This copies the skill to `~/.claude/skills/vharghzu` (or `$CLAUDE_CONFIG_DIR/skills/vharghzu`). Restart Claude Code and invoke it with **`/vharghzu`**, or just ask it to write something in the language.

## Rebuilding

Editing happens in `content/`. To regenerate the website and the skill bundle:

```bash
pip install markdown
python build.py
```

`build.py` writes `docs/` (the site) and `skill/vharghzu/` (the skill). The downloadable PDF also needs Microsoft Edge; if it's absent, the rest still builds. Validate the lexicon any time with:

```bash
python content/check_lexicon.py content/LEXICON.md
```

## Use & credit

Vhargh'zu is the creative work of **Gert Nelen**, begun December 2026. The grammar, vocabulary and study aids are free to read, learn and use. The **poems** are the author's own — please don't reproduce them without asking. See [LICENSE](LICENSE.md).
