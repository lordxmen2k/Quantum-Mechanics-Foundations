#!/usr/bin/env python3
"""
Shared checks for the manuscript of

    Mathematical Foundations of Quantum Mechanics - For Non Physicists.

Used two ways:
  * build/check_chapter.py NN   -- one chapter, while it is being written;
  * build/check_manuscript.py   -- the whole book, before a build.

The rules a chapter must satisfy are the ones the book describes in its
preface: a lead paragraph, numbered definitions and theorems with proofs,
one takeaway box, a set of exercises whose solutions exist in Appendix B,
index entries, and citations whose titles are in the source ledger.
"""
import json
import pathlib
import re
import sys
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "source"
CH = SRC / "chapters"
SOL = SRC / "solutions"

NCHAPTERS = 30
TOTAL_MIN = 92000

# Per-chapter word budget. The writers are told to aim at the middle.
WORDS = {
    1: (2700, 3700), 2: (2700, 3700), 3: (2600, 3600), 4: (2800, 3800),
    5: (2900, 3900), 6: (2700, 3700), 7: (3200, 4300), 8: (3500, 4600),
    9: (3100, 4100), 10: (3000, 4000), 11: (3100, 4200), 12: (3100, 4200),
    13: (3100, 4200), 14: (3000, 4100), 15: (3200, 4300), 16: (3000, 4100),
    17: (3100, 4200), 18: (3100, 4200), 19: (3200, 4300), 20: (3100, 4200),
    21: (3400, 4600), 22: (3000, 4100), 23: (3000, 4100), 24: (2900, 4000),
    25: (2900, 4000), 26: (3400, 4600), 27: (3200, 4300), 28: (3100, 4200),
    29: (3100, 4200), 30: (3200, 4400),
}

# How many citations each chapter carries at least. Chapters 2 to 6 prove
# what they state and cite nobody; the preface says so.
MIN_CITES = {1: 1, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0}
DEFAULT_CITES = 1

# Chapters that must carry a "From the 1932 text" box.
WANT_HISTORY = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17,
                18, 19, 20, 21, 22, 29, 30}

BANNED = ["TO BE WRITTEN", "TODO", "TBD", "XXX", "PLACEHOLDER", "Lorem ipsum",
          " hmm", "HMM",
          "\\todo", "[TO BE", "as an AI", "language model", "ChatGPT",
          "artificial intelligence", "quantum supremacy will"]

# Phrases that read as filler in a book of this kind.
FILLER = ["it is easy to see", "it is trivial", "obviously", "clearly,",
          "needless to say", "in this chapter we will", "let us now"]

def load_ledger():
    p = ROOT / "research" / "sources.json"
    if not p.exists():
        sys.exit("research/sources.json is missing; run build/gen_sources.py")
    return json.load(p.open(encoding="utf-8"))


def norm_title(text):
    text = text.replace("\\&", "&").replace("\\%", "%").replace("\\_", "_")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-z0-9]+", " ", text.lower())
    return re.sub(r"\s+", " ", text).strip()


def ledger_titles(rows):
    return sorted({norm_title(r["title"]) for r in rows if norm_title(r["title"])})


def strip_tex(text):
    text = re.sub(r"(?<!\\)%.*", "", text)
    text = re.sub(r"\\begin\{[^}]*\}(\[[^\]]*\])?(\{[^{}]*\})?", " ", text)
    text = re.sub(r"\\end\{[^}]*\}", " ", text)
    text = re.sub(r"\\[a-zA-Z@]+\*?(\[[^\]]*\])?", " ", text)
    text = re.sub(r"[{}$&_^~\\]", " ", text)
    return text


def word_count(text):
    text = strip_tex(text)
    return len([w for w in text.split() if re.search(r"[A-Za-z0-9]", w)])


def cites(text):
    return re.findall(r"\\sref\{([^{}]*)\}\{([^{}]*)\}", text)


def environments(text):
    begins = re.findall(r"\\begin\{([^}]*)\}", text)
    ends = re.findall(r"\\end\{([^}]*)\}", text)
    return begins, ends


def check_chapter(num, rows, quiet=False):
    """Return a list of (name, ok, detail) for one chapter."""
    res = []

    def chk(name, ok, detail=""):
        res.append((name, bool(ok), detail))
        if not quiet:
            print("[%s] ch%02d %s%s" % ("ok" if ok else "FAIL", num, name,
                                        ("  " + detail) if detail else ""))
        return bool(ok)

    f = CH / ("ch%02d.tex" % num)
    s = SOL / ("ch%02d.tex" % num)
    if not chk("file exists", f.exists()):
        return res
    txt = f.read_text(encoding="utf-8")

    chk("has \\chapter", bool(re.search(r"\\chapter\{[^{}]+\}", txt)))
    chk("has \\label{ch:%02d}" % num, ("\\label{ch:%02d}" % num) in txt)
    chk("has a lead paragraph", bool(re.search(r"\\chapterlead\{[^{}]{20,}\}", txt)))
    chk("has a definition", "\\begin{definition}" in txt)
    chk("has a theorem", "\\begin{theorem}" in txt)
    chk("has a proof", "\\begin{proof}" in txt)

    n_take = txt.count("\\begin{takeaway}")
    chk("one takeaway box", n_take == 1, "%d found" % n_take)
    n_hist = txt.count("\\begin{history}")
    chk("has a 1932 box", n_hist >= 1 if num in WANT_HISTORY else n_hist <= 2,
        "%d found" % n_hist)
    n_warn = txt.count("\\begin{warning}")
    chk("at most one warning box", n_warn <= 1, "%d found" % n_warn)

    # exercises and their solutions
    exs = re.findall(r"\\label\{ex:%02d\.(\d+)\}" % num, txt)
    chk("4 to 6 exercises", 4 <= len(exs) <= 6, "%d found" % len(exs))
    chk("exercises numbered in order", exs == [str(i) for i in range(1, len(exs) + 1)],
        ",".join(exs))
    sols = []
    if s.exists():
        sols = re.findall(r"\\begin\{solution\}\{ex:%02d\.(\d+)\}" % num,
                          s.read_text(encoding="utf-8"))
    chk("a solution for every exercise in Appendix B", sols == exs,
        "solutions %s vs exercises %s" % (",".join(sols), ",".join(exs)))

    # index and citations
    n_idx = len(re.findall(r"\\idx\{", txt))
    chk("at least 3 index entries", n_idx >= 3, "%d found" % n_idx)
    cs = cites(txt)
    need = MIN_CITES.get(num, DEFAULT_CITES)
    titles = ledger_titles(rows)
    bad = []
    for t, _d in cs:
        nt = norm_title(t)
        if len(nt) < 8 or not any(nt in lt for lt in titles):
            bad.append(t[:50])
    chk("at least %d citation%s" % (need, "" if need == 1 else "s"),
        len(cs) >= need, "%d found" % len(cs))
    chk("every cited title is in the ledger", not bad, "; ".join(bad[:3]))

    # An \idx{term} is silent: it prints nothing. Written where the term
    # itself is needed ("a space is \idx{complete} if ...") it swallows the
    # word and leaves a hole in the sentence. Two shapes are caught.
    swallow = []
    for mm in re.finditer(r"\\idx\{([^{}]*)\}", txt):
        arg = mm.group(1)
        if any(c in arg for c in "!@\\$"):
            continue
        pre = txt[max(0, mm.start() - 80):mm.start()]
        post = txt[mm.end():mm.end() + 40]
        # labels, cross-references and theorem titles are not printed next
        # to the entry; strip them before asking whether the word is there.
        def bare(z):
            z = re.sub(r"\\(label|ref|eqref|cite|sref)\{[^{}]*\}(\{[^{}]*\})?", " ", z)
            z = re.sub(r"\\begin\{[^{}]*\}(\[[^\]]*\])?", " ", z)
            return re.sub(r"\\end\{[^{}]*\}", " ", z)
        win = re.sub(r"[^a-z0-9]+", " ", (bare(pre[-70:]) + " " + bare(post[:45])).lower())
        flat = re.sub(r"[^a-z0-9]+", " ", arg.lower()).strip()
        if flat in win:
            continue
        # a related printed form ("noncontextual" for the term
        # "noncontextuality") counts as present.
        first = flat.split()[0] if flat else ""
        if len(first) >= 6 and any(w[:6] == first[:6] for w in win.split()):
            continue
        before = pre.rstrip()
        last = re.sub(r"[^A-Za-z]", "", before.split()[-1]) if before.split() else ""
        hole = last.lower() in {"a", "an", "the", "is", "are", "of", "and", "or",
                               "be", "as", "called", "named", "becomes"}
        subject = bool(re.search(r"(\n\s*)+$", pre)) and re.match(r"\s*[a-z]", post)
        if hole or subject:
            swallow.append(arg)
    chk("no index entry swallows its word", not swallow,
        "; ".join(swallow[:3]))

    # words
    w = word_count(txt)
    lo, hi = WORDS[num]
    chk("word count in %d-%d" % (lo, hi), lo <= w <= hi, "%d words" % w)

    # LaTeX hygiene
    # \footnotesize is a font size, not a footnote; \footnotemark and
    # \footnotetext are the real things to ban.
    chk("no footnote", not re.search(r"\\footnote(?!size)", txt))
    chk("no \\cite", "\\cite" not in txt)
    chk("no displayed $$", "$$" not in txt)
    b, e = environments(txt)
    chk("environments balanced", sorted(b) == sorted(e),
        "begin %d end %d" % (len(b), len(e)))
    chk("dollar signs balanced", txt.replace("\\$", "").count("$") % 2 == 0)
    chk("braces balanced",
        txt.replace("\\{", "").replace("\\}", "").count("{")
        == txt.replace("\\{", "").replace("\\}", "").count("}"))
    low = txt.lower()
    hit = [p for p in BANNED if p.lower() in low]
    chk("no placeholder", not hit, "; ".join(hit[:3]))
    fill = [p for p in FILLER if p in low]
    chk("no filler phrases", not fill, "; ".join(fill[:3]))
    if s.exists():
        stxt = s.read_text(encoding="utf-8")
        sb, se = environments(stxt)
        chk("solution environments balanced", sorted(sb) == sorted(se))
        chk("no chapter command in the solutions",
            "\\chapter" not in stxt and "\\section" not in stxt)
    return res


if __name__ == "__main__":
    rows = load_ledger()
    if len(sys.argv) != 2:
        sys.exit("usage: python3 build/check_chapter.py NN")
    num = int(sys.argv[1])
    rs = check_chapter(num, rows)
    fails = [r for r in rs if not r[1]]
    print("\n%d checks, %d failed" % (len(rs), len(fails)))
    sys.exit(1 if fails else 0)
