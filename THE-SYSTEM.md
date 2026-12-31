# The Clear Writing System

A method for getting an AI to write long-form articles that sound like you, and do not read as AI.

---

## The problem, stated properly

Ask any AI to write an article and it writes to an average. It has read everything, so it produces the middle of everything: sentences of a certain length, paragraphs of a certain shape, three-item lists, a thesis in the opening paragraph, a tidy summary at the end. Competent, forgettable, and increasingly easy to spot.

Most advice about this tells you to ask for a different tone. That does not work, because tone is the surface. What makes writing recognisably one person's is structural: how long their sentences run, how they open, whether they hedge, where they put the conclusion, what they refuse to spell out.

So this system does two things.

**It gives the AI a target that is not the average.** Instead of asking for "a conversational tone", you hand it a piece of writing you admire, measured, and tell it to hit those numbers.

**It gives you a rubric you can score.** When the draft comes back you check it against the numbers rather than squinting at it and feeling vaguely dissatisfied.

The whole thing takes about forty minutes to set up once, and then every article after that is a voice note and one prompt.

---

## Step 1: Choose your benchmark

A benchmark is just **three pieces of writing you would be proud to have written**, which you measure so the AI has something real to aim at instead of its own defaults.

They can be your own best work, which is the strongest option. They can be writing by someone whose voice you want to learn from. They can be a mix. They should be the same *kind* of writing you intend to produce, because an essay benchmark will not help you write a newsletter.

### If you do not have three pieces yet

Most people starting a personal brand do not, and that is fine. **The system ships with a default and works out of the box.**

```
python3 measure.py draft.md
```

With no benchmark of your own, that scores against `default-benchmark.json`: a general band for long-form personal writing, built by averaging a published writer's retrospective and forward-looking work and then widening it. It is not anyone's voice. It is a sane middle that will keep you out of the obvious AI traps while you find your own.

**Then replace it.** The fastest route to a benchmark of your own is to write three pieces using the default, keep the ones you like, and profile those. You will have your own numbers within a month, and they will be better than anything you could have picked at the start.

The method is the product. The numbers are just what the method produced for one person, once.

## Step 2: Measure it

```
python3 measure.py --profile best1.md best2.md best3.md
```

This writes `my-benchmark.json`: your mean sentence length, your paragraph length, your hedge and emphasis rates, how often you ask questions, how many named things you use. From then on:

```
python3 measure.py draft.md --mode mine
```

Scores any draft against your own writing rather than against a generic ideal.

Expect surprises. Most people's sentences are longer than they think, and most AI drafts come back far shorter than the person's real writing. That single gap accounts for a lot of the "this doesn't sound like me" feeling.

## Step 3: Work in three stages

Not one. Asking for a finished article in one pass is why AI writing comes back generic: the model has to invent structure, content and polish simultaneously, and it reaches for its defaults on all three.

**Stage 1 — the raw draft.** Record a voice note explaining your subject the way you would explain it to a friend. Transcribe it. **That transcript is the draft.** The AI's job is to clean it up: fix grammar, repair false starts, cut the repetitions that only exist because you were speaking, and smooth the transitions. Nothing else.

The test: a Stage 1 draft that is shorter than your transcript has failed. Speech cleaned into prose normally runs slightly longer, because loose clauses become grammatical ones.

**Stage 2 — the cut.** Now ask what the article is actually about, and which parts are competing with that. Most first drafts contain two articles. Have the AI list the threads it would remove and why, show you the version without them, and leave the decision to you.

Where does the cut material go? Post it as a comment under your own article. Readers who want it will find it, and the piece itself stays focused. This is better than deleting and better than keeping.

**Stage 3 — the final, scored.** The cohesive version, with the rubric filled in. You should be able to read the scores and know whether to publish without rereading the draft.

## Step 4: Score it

Run the rubric. If something is out of band, the fixes are mechanical:

| Out of band | Fix |
|---|---|
| Sentences too short | Joins, not rewrites. Replace a full stop with *and*, *because*, *so*, *since*. Change nothing else. |
| Paragraphs too short | The AI broke them up. Ask it to restore your paragraphing and change no words. |
| Too few named things | It diluted. Go back to your transcript and reinstate every name, figure and date. |
| Reads tentative | It kept the hedges and dropped the emphasis. Both belong. |
| Reads arrogant | The reverse. |
| Shorter than the transcript | It condensed. Reject and start again. |

---

# The craft rules

These hold for most writers, whatever the voice. Adjust what does not suit you, but know what you are adjusting.

## Structure

**Open with a scene, not the thesis.** A time, a person, a specific moment. "Around this time last year, someone asked me…" beats "Artificial intelligence is transforming every industry." Start further back than seems necessary; the background that looks unconnected is what frames the point.

**Build, then stop short.** Lay the argument one block at a time, each block earning the next, until the conclusion is unavoidable. Then do not state it. A reader who arrives at a conclusion themselves is far more convinced than one who was handed it, and they remember it as partly their own.

This is the single biggest difference between writing that persuades and writing that informs.

**Let the framework emerge.** Never write "there are three key reasons" before you have earned them. If you walk the reader through the history, the structure surfaces by itself and feels discovered rather than imposed.

**Evidence before claims, unless you are forecasting.** Retrospective writing puts the history first and the conclusion last. A piece about the future has no history to put first, and inventing a runway for a forecast is worse than leading with it. There, your supporting data sits beside the claims instead.

**Signpost your digressions, do not delete them.** A writer cuts the tangent. A speaker tells the room they are coming back: *"Anyway, back to the story…"* The digressions are often the most human thing in the piece. What makes them work is the return.

**Plant and return, when the material wants it.** Set something down early, mention you will come back to it, then collect it at the close. Used well it is the most satisfying structural move available. Used in every article it becomes a tic.

## Evidence

**Specific beats general, always.** Not "a significant delivery fee" but "₦300". Not "a leading platform" but the name. Not "several years" but "eight years". Vagueness is the single clearest signal that a draft has been through a machine.

**Count your named things.** Open the draft and count the distinct names, figures, dates and places in it. Fewer than about fifteen in two thousand words and the piece is abstract, however long it is. This catches a kind of hollowing-out that word count cannot see.

**Lived evidence before cited evidence.** Something you saw outranks something you read. Reach for an outside authority only to reinforce a point already standing on your own ground, never to build one.

**Never let an AI invent a detail.** If a fact is missing it should ask you or leave a gap. A fabricated specific in your voice is worse than no specific at all, and it is the thing most likely to end up embarrassing you in public.

## Explaining

**Stage a scene instead of defining a term.** To explain a concept, put people in a room and show it happening. Then give one physical analogy. This is how good speakers teach, and it is almost entirely absent from AI prose, which defines.

**Then trust the reader.** You do not have to explain what the scene meant.

## Certainty

Most writing advice says to be confident. That is wrong, or at least incomplete.

**Hedges** (*probably, maybe, I think, it seems, I suspect*) do real work. They hand the reader an opinion you are still turning over, so they weigh it alongside you rather than accepting or rejecting it. A piece with no hedges reads like a lecture.

**Intensifiers** (*of course, really, definitely, in fact*) do the opposite work, and you need both. A draft that keeps the hedges and loses the emphasis reads tentative from end to end. The movement between the two is most of what makes prose sound like a person thinking.

**The rate depends on what you are doing.** Writing about what happened, you were there, so you can plant your feet. Writing about what is coming, nobody knows, so you soften. One worked example: a retrospective piece at 5.4 hedges per thousand words against a predictive piece at 15.8. Roughly a threefold difference, in the same voice, three months apart.

**Think versus believe.** A cheap and effective final pass. Use *I believe* for a position you could defend as something that might be proven right. Use *I think* for an opinion you accept may never be fact. Then go through the draft and sort every one. You will usually find several *I thinks* that are really beliefs, and promoting them removes hedging without flattening anything.

A belief verb plus a modal is not automatically a mistake. "I believe this is probably where it goes" carries conviction and keeps the door open at the same time.

**Hedge the claim, never the fact.** "I probably got that wrong" is a hedge. "The project faced some challenges" in place of "the project failed and cost me a year" is not a hedge, it is a euphemism, and it removes the thing the reader came for.

## Sentences and paragraphs

Write to your own measured numbers if you have them, or to the shipped default if you do not. As orientation, one published long-form writer's figures:

| | |
|---|---|
| Mean sentence | 22 words |
| Median paragraph | 44 words |
| Sentences of six words or fewer | 6% |

Most AI drafts come back at 14 to 16 words per sentence and 25 to 35 per paragraph. That is the choppiness people notice without being able to name.

**Short sentences are rare and therefore land.** Keep them for turns in the argument. A run of them kills the flow entirely, which is the opposite of what the advice to "write punchy" suggests.

**Flow beats punch.** Let ideas accumulate inside a paragraph before you stop one.

## Punctuation

**No em dashes.** Right or wrong, the em dash has become the single fastest way for a reader to decide a piece was machine-written. Models produce them constantly. Strip them all.

**Consider dropping en dashes too.** Same reasoning. An ellipsis or a comma does the job, and nobody suspects an ellipsis.

**The parenthesis is underused.** It is an aside passed sideways to the reader, and it reads warm rather than interrupting.

**The ellipsis is a held beat.** Not a trail-off, not hesitation. A pause before a turn: *"I thought it might be a fluke… and I was right."*

**Exclamation marks: effectively none.**

## Lists and rhythm

**Vary the length of your lists.** Three-item lists feel satisfying, which is exactly why they are everywhere in marketing copy and in AI output. Paragraph after paragraph of tricolons is one of the loudest tells there is. Write two items when you have two, four when you have four. Let the content decide.

**Prose does the work.** Do not break into bullets because a section would scan better. Bullets in a personal essay are a confession that the argument was not built.

## Headlines

Identify what the piece builds towards, then write the title around that, in a way that makes the reader imagine or question something. Not a title that summarises what they are about to learn, and not search-engine phrasing.

The common mistake is titling the article after its most dramatic ingredient rather than its actual subject.

---

# The AI tell checklist

Strip these before publishing. They are not bad words in themselves; they are simply over-represented in machine output to the point of being diagnostic.

**Words:** delve, leverage, foster, elevate, spearhead, acumen, underpin, unprecedented, transformative, game-changing, ecosystem (standing in for something specific), landscape, realm, tapestry, testament.

**Phrases:** "in today's fast-paced world", "at the intersection of", "unlocking potential", "navigating the complexities of", "a testament to", "it is worth noting that", "when it comes to", "the world of".

**Constructions:** "It's not just X, it's Y." "Not only X, but also Y." "This is more than just X." Any sentence that is a triplet of parallel clauses. A closing paragraph beginning "Ultimately" or "At the end of the day".

**Shapes:** em dashes. Three-item lists in consecutive paragraphs. A thesis statement in the opening paragraph. A summary paragraph at the close that restates what you just read. Every paragraph the same length.

---

# Troubleshooting

| Symptom | What went wrong | What to do |
|---|---|---|
| Reads well but is not yours | The AI wrote its own argument in your register | The worst failure, and unfixable by editing. Go back to the transcript and ask which sentences came from you |
| Reads fine but flat | It kept your argument and removed the specifics | Count the named things. Reinstate from the transcript |
| Choppy | It wrote to its defaults, not your numbers | Ask for joins only, nothing else changed |
| Tentative throughout | Hedges kept, emphasis dropped | Ask for both counts; emphasis should be roughly half the hedges |
| Shorter than your transcript | It condensed | Always a rejection |
| Two articles in one | No Stage 2 | Ask what the piece is about in one sentence, then cut what is not that |
| Dashes everywhere | Model default | Non-negotiable. Ask again |

---

# The forty-minute setup

1. Pick three pieces you would be proud to have written. **No three pieces? Skip to 3, the default covers you.**
2. Run `measure.py --profile` on them.
3. Paste `PROMPT.md` into your AI's custom instructions, project, or Gem. It arrives with the default numbers already filled in; swap yours in once you have them.
4. Attach your benchmark pieces as files, if you have any.
5. Record a voice note about something you actually want to say.

Then every article after that is a voice note and one message.

---

*This system was built by measuring one writer's work in detail and discovering that the general advice was wrong for them in almost every particular. That is the real lesson: measure your own, trust that, and let the averages belong to everyone else.*
