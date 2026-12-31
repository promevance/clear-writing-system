#!/usr/bin/env python3
"""
measure.py - build a benchmark from your own writing, then score drafts against it.

    python3 measure.py --profile best1.md best2.md best3.md   # writes my-benchmark.json
    python3 measure.py draft.md --mode mine                   # score against your own numbers
    python3 measure.py draft.md --mode review                 # generic retrospective bands
    python3 measure.py draft.md --mode prediction             # generic forward-looking bands
    python3 measure.py draft.md --against best1.md            # straight side-by-side

The generic bands are a starting point only. Profile your own writing and use
--mode mine: that is the whole point of the system.

No dependencies. Python 3.8+.
"""
import json, os
import re, sys, argparse, unicodedata

HEDGES = ["probably", "maybe", "perhaps", "i think", "i guess", "i suppose",
          "might", "sort of", "kind of", "almost", "seems", "for the most part",
          "generally", "mostly", "could", "i am not too sure", "i would not be surprised"]

INTENSIFIERS = ["literally", "precisely", "actually", "really", "definitely",
                "genuinely", "absolutely", "exactly", "every single", "of course",
                "simply", "pretty much", "i believe", "i do know", "i know for sure",
                "in fact"]

AI_TELLS = ["delve", "leverage", "foster", "elevate", "spearhead", "acumen",
            "underpin", "unprecedented", "transformative", "game-changing",
            "at the intersection of", "in today's fast-paced world",
            "unlocking potential", "navigating the complexities",
            "a testament to", "it is worth noting that", "ecosystem",
            "it's not just", "not only", "more than just"]

TARGETS = {
    # Starting bands only. Profile your own writing with --profile and use
    # --mode mine: generic targets are the thing this system exists to replace.
    # "default" loads from default-benchmark.json and is what runs if you have
    # not profiled your own writing yet. "review" and "prediction" are the two
    # ends of the range. "mine" is the goal: your own numbers, from --profile.
    "review":     dict(words=(2040, 2760), sentence=(20, 23), para=(38, 55),
                       hedge=(4, 9), intens=(3, 6), questions=(0, 2), named=25),
    "prediction": dict(words=(2040, 2760), sentence=(18, 22), para=(38, 55),
                       hedge=(14, 20), intens=(6, 12), questions=(4, 10), named=15),
}

PROPER = re.compile(r"\b(?!The|This|That|And|But|So|I|A|An|In|On|At|For|If|It|We|You|My|He|She|They|When|What|Why|How|Of|To|Then|There|Here|Now|Every|Most|Some|Which|While|After|Before|Because|Instead|Today|Tomorrow|Yes|No|Anyway|Anyways|Work|Think|Any|Let)[A-Z][a-zA-Z0-9&.\u2019'-]+\b")


def strip_meta(t):
    t = re.sub(r"^\s*#.*$", "", t, flags=re.M)        # headings
    t = re.sub(r"^\s*\*.*\*\s*$", "", t, flags=re.M)   # italic standalone lines
    t = re.sub(r"\[[^\]]*\]", "", t)                   # [Image: ...] markers
    return t


def band(value, lo, hi):
    return "ok " if lo <= value <= hi else ("LOW" if value < lo else "HIGH")


def analyse(text):
    body = strip_meta(text)
    low = body.lower()
    n = len(body.split()) or 1
    sents = [s for s in re.split(r"[.!?]+[\s\n]", body) if s.strip()]
    sl = [len(s.split()) for s in sents] or [0]
    paras = [p for p in body.split("\n") if len(p.split()) > 3]
    pl = sorted(len(p.split()) for p in paras) or [0]
    per_k = lambda items: 1000 * sum(low.count(x) for x in items) / n
    return dict(
        words=n,
        sentences=len(sents),
        sentence=sum(sl) / len(sl),
        short=100 * sum(1 for x in sl if x <= 6) / len(sl),
        para=pl[len(pl) // 2],
        hedge=per_k(HEDGES),
        intens=per_k(INTENSIFIERS),
        questions=body.count("?"),
        named=len(set(PROPER.findall(body))),
        em=body.count("\u2014"),
        en=body.count("\u2013"),
        ellipsis=body.count("...") + body.count("\u2026"),
        contractions=low.count("n't") + low.count("\u2019t") + low.count("'s ") + low.count("\u2019s "),
        ai_tells=sorted({x for x in AI_TELLS if x in low}),
        i_think=low.count("i think"),
        i_believe=low.count("i believe"),
    )


def report(path, mode):
    a = analyse(open(path, encoding="utf-8").read())
    t = TARGETS[mode]
    print(f"\n  {path}   mode: {mode}\n  " + "-" * 62)
    rows = [
        ("length (words)",      a["words"],     t["words"],    "{:.0f}"),
        ("mean sentence",       a["sentence"],  t["sentence"], "{:.1f}"),
        ("median paragraph",    a["para"],      t["para"],     "{:.0f}"),
        ("hedges / 1k",         a["hedge"],     t["hedge"],    "{:.1f}"),
        ("intensifiers / 1k",   a["intens"],    t["intens"],   "{:.1f}"),
        ("questions",           a["questions"], t["questions"],"{:.0f}"),
    ]
    for label, val, (lo, hi), fmt in rows:
        print(f"  {label:<22}{fmt.format(val):>8}   target {lo}-{hi:<8} {band(val, lo, hi)}")
    print(f"  {'named things':<22}{a['named']:>8}   target {t['named']}+       "
          f"{'ok ' if a['named'] >= t['named'] else 'LOW'}")
    print(f"  {'short sents (<=6w)':<22}{a['short']:>7.1f}%   target 5-15      {band(a['short'], 5, 15)}")
    print("  " + "-" * 62)
    print(f"  em dashes {a['em']}   en dashes {a['en']}        "
          f"{'PASS' if a['em'] == 0 and a['en'] == 0 else '*** FAIL ***'}")
    print(f"  ellipses {a['ellipsis']}   contractions {a['contractions']}   "
          f"I think {a['i_think']} / I believe {a['i_believe']}")
    if a["ai_tells"]:
        print(f"  AI tells found: {', '.join(a['ai_tells'])}")
    else:
        print("  AI tells: none")
    print()
    return a


def compare(path, ref):
    a, b = analyse(open(path, encoding="utf-8").read()), analyse(open(ref, encoding="utf-8").read())
    print(f"\n  {'':<22}{'draft':>10}{'benchmark':>12}\n  " + "-" * 46)
    for k, fmt in [("words", "{:.0f}"), ("sentence", "{:.1f}"), ("para", "{:.0f}"),
                   ("hedge", "{:.1f}"), ("intens", "{:.1f}"), ("questions", "{:.0f}"),
                   ("named", "{:.0f}"), ("em", "{:.0f}"), ("en", "{:.0f}")]:
        print(f"  {k:<22}{fmt.format(a[k]):>10}{fmt.format(b[k]):>12}")
    print()


def profile(paths, out="my-benchmark.json"):
    runs = [analyse(open(p, encoding="utf-8").read()) for p in paths]
    avg = lambda k: sum(r[k] for r in runs) / len(runs)
    spread = lambda k, pct: (round(avg(k) * (1 - pct), 1), round(avg(k) * (1 + pct), 1))
    b = dict(
        source=paths,
        words=(int(avg("words") * 0.85), int(avg("words") * 1.15)),
        sentence=spread("sentence", 0.10),
        para=spread("para", 0.20),
        hedge=spread("hedge", 0.35),
        intens=spread("intens", 0.35),
        questions=(max(0, int(avg("questions") * 0.5)), int(avg("questions") * 1.8) + 1),
        named=int(avg("named") * 0.7),
    )
    json.dump(b, open(out, "w"), indent=2)
    print(f"\n  Profiled {len(paths)} file(s) -> {out}\n  " + "-" * 50)
    for k in ["words", "sentence", "para", "hedge", "intens", "questions"]:
        print(f"  {k:<14}{str(b[k]):>22}")
    print(f"  {'named things':<14}{str(b['named']) + '+':>22}")
    print(f"\n  Now run:  python3 measure.py draft.md --mode mine\n")


if __name__ == "__main__":
    try:
        import signal
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)   # tolerate `| head`
    except (ImportError, AttributeError, ValueError):
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("file", nargs="?")
    ap.add_argument("--profile", nargs="+", help="build my-benchmark.json from your own best work")
    ap.add_argument("--mode", choices=["default", "review", "prediction", "mine"], default="mine")
    ap.add_argument("--against", help="compare with a benchmark file instead of the bands")
    args = ap.parse_args()
    if args.profile:
        profile(args.profile); sys.exit()
    if not args.file:
        ap.error("give a file to score, or --profile to build a benchmark")
    HERE = os.path.dirname(os.path.abspath(__file__))

    def load(path, label):
        raw = json.load(open(path))
        TARGETS[label] = {k: (tuple(v) if isinstance(v, list) else v)
                          for k, v in raw.items()
                          if k not in ("source", "_comment")}

    if args.mode == "mine" and not os.path.exists("my-benchmark.json"):
        print("\n  No my-benchmark.json yet, so scoring against the general default.\n"
              "  When you have three pieces you would be proud to have written:\n"
              "    python3 measure.py --profile piece1.md piece2.md piece3.md\n")
        args.mode = "default"
    if args.mode == "mine":
        load("my-benchmark.json", "mine")
    if args.mode == "default":
        d = os.path.join(HERE, "default-benchmark.json")
        if not os.path.exists(d):
            print("  default-benchmark.json is missing from the folder."); sys.exit(1)
        load(d, "default")
    if args.against:
        compare(args.file, args.against)
    else:
        report(args.file, args.mode)
