#!/usr/bin/env python3
"""Style measurement for the TAC CDPE-hazards manuscript (read-only).
Splits Sokol_CDPEHazards_TAC_Manuscript_rev.md into sections and reports
sentence-length stats, paragraph architecture, hedging, first person,
colon constructions, Discussion citation density, abstract stats.
"""
import re, statistics, sys
from pathlib import Path

SRC = Path("Sokol_CDPEHazards_TAC_Manuscript_rev.md")
text = SRC.read_text(encoding="utf-8")

ABBR = ["U.S", "U.S.A", "et al", "Fig", "Figs", "Sects", "Sect", "vs",
        "No", "ca", "e.g", "i.e", "Dr", "St", "Mt", "Jan", "Feb", "Mar",
        "Apr", "Jun", "Jul", "Aug", "Sep", "Sept", "Oct", "Nov", "Dec",
        "Eq", "Eqs", "Ref", "Refs", "Vol", "pp", "approx", "Inc", "Ltd"]

def protect(s):
    for a in ABBR:
        s = s.replace(a + ".", a + "\x00")
    return s

def split_sentences(par):
    """Split one paragraph into sentences; returns list of sentence strings."""
    p = protect(par.strip())
    # split on . ! ? followed by space + capital/quote/digit, or end
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z0-9"“\(\[])', p)
    out = []
    for x in parts:
        x = x.replace("\x00", ".").strip()
        if x:
            out.append(x)
    return out

def words(s):
    s = re.sub(r'\[@[^\]]+\]', ' ', s)   # strip pandoc citations
    s = re.sub(r'[*_`#]', ' ', s)
    return [w for w in s.split() if re.search(r'[A-Za-z0-9]', w)]

# --- split into sections on "# " headings ---
lines = text.splitlines()
sections = []  # (heading, [paragraph lines])
cur_head, cur = "preamble", []
for ln in lines:
    if ln.startswith("# "):
        sections.append((cur_head, cur))
        cur_head, cur = ln[2:].strip(), []
    else:
        cur.append(ln)
sections.append((cur_head, cur))

def paras_of(block_lines):
    blob = "\n".join(block_lines)
    # paragraphs = blocks separated by blank lines, excluding tables/figures/captions
    chunks = [c.strip() for c in blob.split("\n\n")]
    out = []
    for c in chunks:
        if not c:
            continue
        if c.startswith("|") or c.startswith("![") or c.startswith("Figure") \
           or c.startswith("Table") or c.startswith("$$") or c.startswith("---"):
            continue
        if re.match(r'^\|', c):
            continue
        out.append(c)
    return out

HEDGES = ["suggest", "suggests", "suggested", "suggesting", "may", "might",
          "likely", "probably", "possibly", "perhaps", "appears", "appear",
          "seem", "seems", "seemed", "could", "indicat", "impl", "consistent with",
          "plausib", "conceivab", "tend to", "tends to"]

print(f"== {SRC.name} ==\n")
all_sents = []
for head, block in sections:
    paras = paras_of(block)
    sents = []
    for p in paras:
        # skip table-ish paragraphs (contain | separators)
        if "|" in p and p.count("|") > 3:
            continue
        sents.extend(split_sentences(p))
    if not sents:
        continue
    lens = [len(words(s)) for s in sents]
    all_sents.extend(sents)
    nw = sum(lens)
    para_sent_counts = []
    for p in paras:
        if "|" in p and p.count("|") > 3:
            continue
        para_sent_counts.append(len(split_sentences(p)))
    single = sum(1 for n in para_sent_counts if n == 1)
    print(f"--- {head} ---")
    print(f"  paragraphs: {len(para_sent_counts)}  sentences: {len(sents)}  words: {nw}")
    print(f"  sent len: mean {statistics.mean(lens):.1f} median {statistics.median(lens)} "
          f"p90 {sorted(lens)[int(0.9*len(lens))]} max {max(lens)} min {min(lens)} sd {statistics.pstdev(lens):.1f}")
    print(f"  sents/para: mean {statistics.mean(para_sent_counts):.2f}  single-sentence paras: {single}/{len(para_sent_counts)}")
    print(f"  <=5-word sentences: {sum(1 for L in lens if L<=5)}  <=10-word: {sum(1 for L in lens if L<=10)}  >40-word: {sum(1 for L in lens if L>40)}")
    # hedges
    joined = " ".join(sents).lower()
    h = {w: len(re.findall(r'\b' + re.escape(w) + r'\w*\b', joined)) for w in HEDGES}
    htot = sum(h.values())
    print(f"  hedges: {htot} ({htot/max(nw,1)*1000:.1f} per 1k words) { {k:v for k,v in h.items() if v} }")
    # first person
    fp = {w: len(re.findall(r'\b' + w + r'\b', joined)) for w in ["we", "our", "us", "i", "my", "me"]}
    # 'i' lowercase single letter is risky; count capital I separately on raw text
    raw = " ".join(sents)
    fp["I(cap)"] = len(re.findall(r'\bI\b', raw))
    print(f"  first person: {fp}")
    # colons
    colon_sents = [s for s in sents if ":" in s]
    print(f"  colon-bearing sentences: {len(colon_sents)}")
    for s in colon_sents:
        print(f"    COLON: {s[:160]}")
    # citations
    cites = re.findall(r'\[@[^\]]+\]', " ".join(sents))
    print(f"  citation groups: {len(cites)}")
    print()

print("== WHOLE MANUSCRIPT (prose sections) ==")
lens = [len(words(s)) for s in all_sents]
print(f"sentences: {len(all_sents)} words: {sum(lens)}")
print(f"mean {statistics.mean(lens):.1f} median {statistics.median(lens)} "
      f"p90 {sorted(lens)[int(0.9*len(lens))]} max {max(lens)} sd {statistics.pstdev(lens):.1f}")
print(f"<=5 words: {sum(1 for L in lens if L<=5)}  >40 words: {sum(1 for L in lens if L>40)}")

# abstract
abs_m = re.search(r'## Abstract\n\n(.*?)\n\n', text, re.S)
if abs_m:
    a = abs_m.group(1)
    asents = split_sentences(a)
    print("\n== ABSTRACT ==")
    print(f"words: {len(words(a))} sentences: {len(asents)}")
    for s in asents:
        print(f"  [{len(words(s))}w] {s}")

# Discussion citation density
for head, block in sections:
    if head.startswith("4."):
        paras = [p for p in paras_of(block) if not ("|" in p and p.count("|") > 3)]
        print("\n== DISCUSSION paragraph-by-paragraph ==")
        for i, p in enumerate(paras, 1):
            ss = split_sentences(p)
            cc = len(re.findall(r'\[@[^\]]+\]', p))
            print(f"  P{i}: {len(ss)} sents, {cc} cites, {len(words(p))} words :: {p[:110]}...")

# enumeration / First-Second check
print("\n== ENUMERATION / SIGNPOST CHECK ==")
for m in re.finditer(r'(?m)^(?:First|Second|Third|Fourth|Fifth|Finally|Lastly)[,.]', text):
    print("  line-start enumerator:", text[max(0,m.start()-40):m.start()+30].replace("\n"," "))
for m in re.finditer(r'\bFirst,|\bSecond,|\bThird,|\bFourth,', text):
    print("  mid-text enumerator:", text[max(0,m.start()-60):m.start()+40].replace("\n"," "))

# heading inventory
print("\n== HEADINGS ==")
for ln in lines:
    if ln.startswith("#"):
        print(" ", ln)
