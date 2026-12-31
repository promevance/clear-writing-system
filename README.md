# The Clear Writing System

Get an AI to write long-form articles that sound like you, and do not read as AI.

Not a set of prompts. A method: give your material a shape, make the AI show you its structure before it writes, and score what comes back against real numbers.

## Why this exists

Ask an AI for an article and it writes to an average, because it has read everything and produces the middle of everything. Asking for "a more conversational tone" does not fix it, because tone is the surface. What makes writing recognisably one person's is structural, and structure can be chosen, checked and measured.

## What is in here

| File | |
|---|---|
| `THE-SYSTEM.md` | The method, the six article shapes, and the craft rules. Read this first. |
| `PROMPT.md` | Paste this into ChatGPT, Claude, Gemini or anything else. |
| `measure.py` | Scores a draft. Later, profiles your own writing so it scores against you. |
| `default-benchmark.json` | Sensible starting numbers, used automatically if you have nothing of your own yet. |

## Start honestly

**If you can already talk your way through an idea** — beginning, middle, point, roughly in order — your transcript is most of an article already and the AI mainly tidies it.

**If you cannot, yet** — your thoughts come out tangled, or you start in the middle, or you circle the same point four times — that is the normal starting place. It does mean you must not let an AI simply clean up your recording, because a tidied ramble is still a ramble. Pick a shape first, and make the AI agree a structure with you before it writes anything. Both steps are in `THE-SYSTEM.md`.

**If English is not your first language** — record in whatever language or mix you think in, and say which. The AI carries your meaning into clear English while keeping your rhythm. You are removing machine-flatness, not accent.

## The loop

```
1. Pick one of the six shapes.             THE-SYSTEM.md, Step 1
2. Talk it out. Say the names and numbers aloud.
3. Make it find the spine and show you, BEFORE it writes.
4. Draft. Your content is sacred, your order is not.
5. Cut the second article into the comments.
6. python3 measure.py draft.md
```

It runs out of the box. No setup, no benchmark of your own needed to start.

## Later, when you have three pieces you are proud of

```
python3 measure.py --profile best1.md best2.md best3.md
python3 measure.py draft.md --mode mine
```

Now it is aiming at you instead of at a reasonable middle. Do not attempt this on day one: you will not have the pieces, and borrowing someone else's numbers too early just makes you a copy of them.

Profile pieces of the same kind. Mixing a retrospective essay with a forward-looking one averages two different registers and gives you bands that fit neither.

## The three rules that matter most

**Your content is sacred, your order is not.** Nothing you said may be silently dropped, softened or made vaguer. But the sequence can move, because you were talking and talking wanders. Ask it to tick off every idea in your transcript against the draft; anything unticked was dropped and you should have been told.

**Build the argument, then stop short of the conclusion.** Readers are far more convinced by something they worked out than by something they were told, and they remember it as partly theirs.

**Count the named things.** Open any draft and count the distinct names, figures, dates and places. Under about fifteen in two thousand words and the piece has been hollowed out, however long it is.

## Licence

Free to use and adapt for your own writing. If you pass it on, say where it came from.

Built by [Evan Promise Chukwubueze](https://evanpromise.com).
