# The Clear Writing System

Get an AI to write long-form articles that sound like you, and do not read as AI.

Not a set of prompts. A method: measure writing you admire, hand the AI those numbers instead of letting it use its defaults, and score what comes back.

## Why this exists

Ask an AI for an article and it writes to an average, because it has read everything and produces the middle of everything. Asking for "a more conversational tone" does not fix it, because tone is the surface. What makes writing recognisably one person's is structural, and structure can be measured.

## What is in here

| File | |
|---|---|
| `THE-SYSTEM.md` | The method and the craft rules. Read this first. |
| `PROMPT.md` | Paste this into ChatGPT, Claude, Gemini or anything else. |
| `measure.py` | Profiles your writing, then scores drafts against it. No dependencies. |
| `default-benchmark.json` | Sensible starting numbers, used automatically if you have nothing of your own yet. |

## No benchmark yet? It still works.

If you are starting a personal brand you probably do not have three articles you are proud of, and may never have thought about what a "reference piece" is. Fine. Run it and the shipped default takes over:

```
python3 measure.py draft.md
```

Everything else in here, the craft rules, the words to strip, the three stages, is the same for everyone. Build your own numbers later, once you have written a few things you like.

## Forty minutes, once

```
# 1. Pick three pieces you would be proud to have written.
#    Skip this if you have none. The default covers you.

python3 measure.py --profile best1.md best2.md best3.md

# 2. Paste PROMPT.md into your AI, with your numbers filled in.
#    Attach the three pieces as files.

# 3. Record a voice note about something you actually want to say.
#    Transcribe it. Send it.

# 4. Score what comes back.

python3 measure.py draft.md --mode mine
```

Then every article after that is a voice note and one message.

## A note on profiling

Profile pieces of the same kind. Mixing a retrospective essay with a forward-looking one averages two different registers and gives you bands that fit neither. If you write both, build two benchmarks.

## The three rules that matter most

**Your transcript is the draft, not source notes.** If the AI hands back something shorter than what you dictated, it summarised you. Reject it. That is the single most common failure and the hardest one to see, because the result reads perfectly well.

**Build the argument, then stop short of the conclusion.** Readers are far more convinced by something they worked out than by something they were told, and they remember it as partly theirs.

**Count the named things.** Open any draft and count the distinct names, figures, dates and places. Under about fifteen in two thousand words and the piece has been hollowed out, however long it is.

## Licence

Free to use and adapt for your own writing. If you pass it on, say where it came from.

Built by [Evan Promise Chukwubueze](https://evanpromise.com).
