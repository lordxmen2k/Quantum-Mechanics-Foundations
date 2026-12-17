#!/usr/bin/env python3
"""
Generate Appendix C from the programs in code/.

Each program is run, its output is captured, and the captured text is written
into source/appendices/c.tex. The appendix therefore prints what the programs
printed, not a transcription of it. build/check_numbers.py re-runs them and
compares, so the appendix cannot go stale.

Usage: python3 build/gen_numbers.py
"""
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "source" / "appendices" / "c.tex"
INDEX = ROOT / "build" / "numbers.json"

PROGRAMS = [
    ("bell_chsh.py", 26,
     "The CHSH value of the singlet at four settings, the best value any "
     "deterministic assignment can reach, and the comparison with the "
     "Tsirelson bound \(2\sqrt2\)."),
    ("uncertainty.py", 11,
     "Robertson's inequality for \(\sigma_x\) and \(\sigma_z\) in four states, "
     "including the state \(\ket{+\ii}\) where the bound is attained."),
    ("entropy.py", 22,
     "The von Neumann entropy of a Bell pair, of its reductions, the mutual "
     "information and the negative conditional entropy."),
    ("povm_discrimination.py", 12,
     "The unambiguous-discrimination POVM for two non-orthogonal qubit states: "
     "that it sums to the identity, is positive, and succeeds with "
     "probability \(1-s\)."),
    ("decoherence.py", 21,
     "The collision model: the factor by which the off-diagonal element "
     "survives \(N\) collisions, and the solution of the dephasing master "
     "equation."),
    ("no_cloning.py", 24,
     "What cloning would require of the inner product, and the demonstration "
     "that a controlled-NOT copies \(\ket0,\ket1\) and not \(\ket+\) ."),
    ("codes.py", 25,
     "The three-qubit code: that its error spaces are orthogonal to each "
     "other and to the code space, that the Knill--Laflamme conditions hold, "
     "and the four syndromes."),
    ("magic_square.py", 27,
     "The Mermin--Peres square: that the nine operators commute inside each of "
     "the six contexts, that the context products are \(+1\) five times and "
     "\(-1\) once, and that the parity contradiction therefore follows."),
]


def run(name):
    p = subprocess.run([sys.executable, str(ROOT / "code" / name)],
                       capture_output=True, text=True, cwd=str(ROOT))
    if p.returncode != 0:
        sys.exit("code/%s failed:\n%s" % (name, p.stderr[-2000:]))
    return p.stdout.rstrip("\n")


def main():
    bodies = {}
    for name, _ch, _desc in PROGRAMS:
        bodies[name] = run(name)

    INDEX.write_text(json.dumps(bodies, indent=1, ensure_ascii=False) + "\n",
                     encoding="utf-8")

    out = []
    out.append(r"\chapter{Checking the Numbers}")
    out.append(r"\label{app:c}")
    out.append("")
    out.append("Every numerical claim in this book is recomputed by a program in the")
    out.append("repository's \texttt{code/} directory. The eight programs listed below")
    out.append("were run to produce the text of this appendix: what is printed is their")
    out.append("output, captured rather than copied, and the build re-runs each one and")
    out.append("compares the result with what is printed here, so the appendix cannot")
    out.append("drift away from the code.")
    out.append("")
    out.append("The programs use only the standard library and \texttt{numpy}. They are")
    out.append("short enough to read in full, and they are meant to be read: each one")
    out.append("computes a quantity that a theorem of the text predicts, and prints the")
    out.append("value so that the theorem can be checked against arithmetic.")
    out.append("")
    out.append(r"\begin{table}[htbp]")
    out.append(r"\centering")
    out.append(r"\small")
    out.append(r"\begin{tabularx}{\textwidth}{@{}l>{\RaggedRight\arraybackslash}Xc@{}}")
    out.append(r"\toprule")
    out.append(r"\textbf{Program} & \textbf{What it checks} & \textbf{Chapter} \\")
    out.append(r"\midrule")
    for name, ch, desc in PROGRAMS:
        out.append(r"\texttt{%s} & %s & \ref{ch:%02d} \\" % (name.replace("_", r"\_"), desc, ch))
    out.append(r"\bottomrule")
    out.append(r"\end{tabularx}")
    out.append(r"\caption{The programs of Appendix~C and the chapters whose claims they check.}")
    out.append(r"\label{tab:c-programs}")
    out.append(r"\end{table}")
    out.append("")
    for name, ch, desc in PROGRAMS:
        out.append(r"\section*{\texttt{%s}}" % name.replace("_", r"\_"))
        out.append(r"\addcontentsline{toc}{section}{\texttt{%s}}" % name.replace("_", r"\_"))
        out.append(desc)
        out.append(r"{\small")
        out.append(r"\begin{verbatim}")
        out.extend(bodies[name].split("\n"))
        out.append(r"\end{verbatim}}")
        out.append("")
    OUT.write_text("\n".join(out) + "\n", encoding="utf-8")
    print("appendix C written from %d programs" % len(PROGRAMS))


if __name__ == "__main__":
    main()
