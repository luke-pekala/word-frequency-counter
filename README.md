# Module B — Word Frequency Counter

**Phase 1 · Python Fundamentals · Weeks 3–4**

A Unix-pipeable CLI tool that analyses text frequency using lists, dicts, sets, and `Counter`. Supports stopword filtering, minimum count thresholds, and top-N output.

---

## Project structure

```
module-b/
├── counter.py          # CLI entry point + argparse
├── analysis.py         # count_words(), top_n(), filter_min()
├── tests/
│   └── test_analysis.py
└── README.md
```

---

## Setup

```bash
# From your python-ai-roadmap repo
cd phase1/module-b
uv init        # no external packages needed — stdlib only
```

---

## Usage

### Interactive (paste text manually)
```bash
python counter.py
python counter.py --top 10
python counter.py --top 10 --min-count 3
python counter.py --stopwords
```

### Piped from a file
```bash
cat speech.txt | python counter.py --top 25
cat myfile.txt | python counter.py --top 20 --stopwords --min-count 2
```

### All flags
| Flag | Short | Default | Description |
|---|---|---|---|
| `--top N` | `-t` | 20 | Show top N words |
| `--min-count N` | `-m` | 1 | Only show words appearing ≥ N times |
| `--stopwords` | `-s` | off | Filter common English stopwords |

---

## Example output

```
── Word Frequency Counter ──────────────────────
  Total tokens  : 1,438
  Unique words  : 412
  Showing       : top 10 (min count: 1)
────────────────────────────────────────────────

     #  Word        Count      %  Chart
  ----  ----------  ------  ------  ------------------------------
     1  nation          12    0.8%  ████████████████████████████
     2  great            9    0.6%  █████████████████████
     3  people           8    0.6%  ███████████████████
     4  war              7    0.5%  ████████████████
     5  dead             6    0.4%  ██████████████
```

---

## Run tests

```bash
pytest
pytest -v          # verbose
pytest --tb=short  # short tracebacks
```

---

## Data structures used

| Structure | Where |
|---|---|
| `list` | Token list from `re.findall()`, list comprehensions |
| `dict` | Word → count mapping returned by `count_words()` |
| `set` | Stopword lookup — O(1) vs list O(n) |
| `tuple` | `(word, count)` pairs returned by `top_n()` |
| `Counter` | Counting tokens efficiently inside `count_words()` |

---

## Skills demonstrated

`lists` `dicts` `sets` `tuples` `list comprehensions` `Counter` `regex` `argparse` `stdin piping` `pytest`

---

## Portfolio entry

**Word Frequency Counter — Python data structures**

A Unix-pipeable CLI tool that analyses text frequency using lists, dicts, sets, and Counter. Supports stopword filtering and top-N output. Built as Module B of a 26-app Python learning roadmap.
