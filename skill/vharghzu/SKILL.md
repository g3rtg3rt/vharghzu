---
name: vharghzu
description: Read, translate into, or compose poetry in Vhargh'zu, the poetic constructed language for feelings and the inner world (the a/e held/moving law, three hearts and three brains, the -ael loves, no "I"). Load when the user wants to write or carry a poem into Vhargh'zu, translate a line, look up or build a word, or check the grammar. Triggers on "Vhargh'zu", "the language", "the conlang", or any request to compose/translate in it.
---

# Vhargh'zu

Vhargh'zu ("the voice of what is kept inside") is a poetic language for feelings and the inner world — soft-spoken, melodic, between Elvish and High Valyrian. Its poems lead it: each poem shows which words are missing, and the language grows to meet it.

## Source of truth — read it first

`LEXICON.md` (in this skill folder) is authoritative. **Read it before inventing, translating, or looking up anything** — words, grammar, pronunciation, building blocks, verses, poems. Words marked **G** are the author's originals; **N** were built during development. The other files beside it:

- `PRIMER.md` — the grammar on one page (the shape you compose with).
- `GLOSSARY.md` — every word, grouped by meaning, with stress.
- `READALONG.md` — the verses and poems, line by line, with word-by-word gloss.
- `check_lexicon.py` — validates stress, the word guide, and that every word used in a verse/poem is a known headword. Run it after any edit to `LEXICON.md`: `python check_lexicon.py LEXICON.md`.

## Locked decisions — do not reopen

- **a is held, e is moving.** This single vowel runs through everything (*vara* keep / *vera* give; *nava* remember / *neva* let go; *Narael* burns in silence / *Nerael* reaches out). When two forms could exist, ask only: held, or moving?
- **Only hearts carry *'G*;** brains stay bare. The sole exception is *'G Nisevar*, used only in *eijnaargami*, when hearts and brains have merged.
- **There is no plain "I".** Feelings and actions happen within a Self: *na yukin* (my), *yukil* (your), *yukir* (their), *yukinel* (our).
- **The loves all end in *-ael*** ("you, held"). Seven of them; *Eijnael* (the whole love) is only ever said with *yukinel*.
- **Verbs carry a feeling in the ending:** *'ri* a deed you do, *'si* what painfully happens to you, *'li* what is done with gladness. The root's last vowel shifts a/e with the sense. The eight old verbs (*ala, ela, sara, sera, vara, vera, nava, neva*) keep their bare form.
- **No adjectives:** the image follows the thing, no comma (*arliva nerou*, a dark crown). A comma makes the two a side-by-side image instead (there is no word for "like").
- **No "who/that" link:** a whole action may follow a thing (*arliva vjierna'ri liva*, a crown that eats light).
- **Time** has no tenses: *Nava* opens the kept past, *Neva* the released past, *Ela* the future; none means now. **Questions** open with *veri*, the open hand.
- ***'Chi* in *Sevil'Chi* is a deliberate mystery** — never propose a meaning for it.
- **Sound:** soft Flemish g; stress on the second-to-last syllable; an apostrophe never moves the stress and is a small breath.

## Composing or carrying a poem over

Follow this method; do not guess at the choices the language forces.

1. **Find the core of each line** — the feeling and image beneath the words, not a literal word-swap.
2. **List the gaps** — which words are missing. Build new ones from existing roots and building blocks (see `LEXICON.md` §9). Prefer an existing word; coin only when needed.
3. **Use the heart's own root for its craving or lack.** Each of the three hearts aches through its own root: *'G Isi* (sees) through the eye — *Isavei*, the eye empty; *'G Ouzwa* (feels others) through reaching — *Zwaveisi*, reaching and finding no one; *'G Nerija* (burns) through fire — *Narael*, burning in silence. The dials: *vei* (without), *-si* (ache), *zwa* (reaching toward), *na 'G [heart]* (localize it). *Missing* leans backward (*vei*, *nava*, *aznarsi*); *craving* leans forward (*zwa*, *zwasi*).
4. **Give a draft plus a back-translation,** and **ask the author** about each choice the language forces — *nava* or *neva* (kept or released), which of the loves, who "our"/"you" is — rather than deciding silently.
5. **Save only after the author approves.** Add it to `LEXICON.md` (verses in §12, poems in §13), then **run the checker**. Entity-free literal characters (literal `—`, `é`) — do not use HTML entities like `&mdash;` inside verse lines, because the checker reads them as words.
6. **Never change an existing poem without asking** — above all *Nara*, the author's first poem written directly in Vhargh'zu.

## Note

This bundled lexicon is the public edition. The author may keep a fuller private lexicon with additional poems; if you are working on the author's own machine and a more complete `LEXICON.md` is available, prefer it — but never copy private poems into any public or shared location.
