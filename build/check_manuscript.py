#!/usr/bin/env python3
"""
The manuscript gate for the whole book.

  * thirty chapters, each passing its own checks;
  * every source in the ledger cited at least once, and nothing cited that is
    not in the ledger;
  * no dangling cross-reference: every \\ref has a \\label somewhere;
  * Appendix B holds the solutions for all thirty chapters;
  * the word budget, the counts the cover states, and the hygiene rules.

Usage: python3 build/check_manuscript.py [--quiet]
Exit status is non-zero if any check fails.
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import gate_lib

ROOT = gate_lib.ROOT
SRC = gate_lib.SRC
CH = gate_lib.CH

BANNED_BOOK = ["verifiability gap", "one-person company", "auditable",
               "the bounded loop", "quantum-bound attestation", "this series",
               "companion volume", "previous book"]

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print("[%s] %s%s" % ("ok" if ok else "FAIL", name,
                         ("  " + detail) if detail else ""))
    return bool(ok)


def main(quiet=False):
    rows = gate_lib.load_ledger()
    titles = gate_lib.ledger_titles(rows)

    files = sorted(CH.glob("ch*.tex"))
    names = [f.name for f in files]
    check("30 chapter files exist",
          len(files) == 30 and all(("ch%02d.tex" % i) in names for i in range(1, 31)),
          "%d found" % len(files))

    total = 0
    per_chapter = {}
    cited = set()
    shape_fail = []
    for i in range(1, 31):
        res = gate_lib.check_chapter(i, rows, quiet=True)
        bad = [r[0] for r in res if not r[1]]
        if bad:
            shape_fail.append("ch%02d: %s" % (i, "; ".join(bad)))
        t = CH / ("ch%02d.tex" % i)
        if t.exists():
            txt = t.read_text(encoding="utf-8")
            w = gate_lib.word_count(txt)
            per_chapter[i] = w
            total += w
            for title, _d in gate_lib.cites(txt):
                nt = gate_lib.norm_title(title)
                for lt in titles:
                    if nt and nt in lt:
                        cited.add(lt)
    check("every chapter passes its own checks", not shape_fail,
          " | ".join(shape_fail[:4]))

    check("total prose words >= %d" % gate_lib.TOTAL_MIN,
          total >= gate_lib.TOTAL_MIN, "%d words" % total)
    print("      per chapter: " + " ".join("%d:%d" % (k, v)
                                            for k, v in sorted(per_chapter.items())))

    uncited = [t for t in titles if t not in cited]
    check("every ledger source is cited at least once", not uncited,
          "%d distinct cited; uncited: %s" % (len(cited), ", ".join(uncited[:6])))

    # cross references
    all_tex = list(SRC.glob("*.tex")) + files + list((SRC / "parts").glob("*.tex")) \
        + list((SRC / "appendices").glob("*.tex")) + list((SRC / "solutions").glob("*.tex"))
    labels = set()
    refs = []
    for f in all_tex:
        t = f.read_text(encoding="utf-8", errors="ignore")
        labels |= set(re.findall(r"\\label\{([^}]*)\}", t))
        for r in re.findall(r"\\ref\{([^}]*)\}", t):
            if not r.startswith("#"):
                refs.append((f.name, r))
    dangling = sorted({"%s -> %s" % (n, r) for n, r in refs if r not in labels})
    check("no dangling cross-reference", not dangling, "; ".join(dangling[:6]))

    # appendix B
    b = (SRC / "appendices" / "b.tex").read_text(encoding="utf-8")
    missing = [i for i in range(1, 31)
               if not re.search(r"\\putsolutions\{ch%02d\}\{" % i, b)]
    check("Appendix B inputs the solutions of all thirty chapters", not missing,
          "missing: " + ", ".join("ch%02d" % i for i in missing))

    # independence and hygiene
    bad = []
    for f in all_tex:
        low = f.read_text(encoding="utf-8", errors="ignore").lower()
        for p in BANNED_BOOK:
            if p in low:
                bad.append("%s: %s" % (f.name, p))
    check("the book does not refer to another book of this author", not bad,
          "; ".join(bad[:4]))

    chars = []
    for f in all_tex:
        t = f.read_text(encoding="utf-8", errors="ignore")
        for ch in t:
            if ord(ch) < 32 and ch not in "\n\t":
                chars.append("%s: U+%04X" % (f.name, ord(ch)))
                break
    check("no control characters in the source", not chars, "; ".join(chars[:4]))

    # the numbers the cover will state
    cover = SRC / "cover_front.tex"
    if cover.exists():
        c = cover.read_text(encoding="utf-8")
        fails = []
        if ("%d SOURCES CHECKED" % len(rows)) not in c:
            fails.append("cover does not state %d sources" % len(rows))
        if ("%d CHAPTERS" % 30) not in c:
            fails.append("cover does not state 30 chapters")
        check("the cover's counts match the repository", not fails, "; ".join(fails))
    else:
        print("[--] cover_front.tex not written yet: count check skipped")

    fails = [r for r in results if not r[1]]
    print("\n%d checks, %d failed" % (len(results), len(fails)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
