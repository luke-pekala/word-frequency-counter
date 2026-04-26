"""
counter.py — CLI entry point for the word frequency counter
Module B: Data Structures

Usage:
    python counter.py --top 20
    python counter.py --top 10 --min-count 3
    python counter.py --stopwords
    cat myfile.txt | python counter.py --top 20
"""

import argparse
import sys

from analysis import STOPWORDS, count_words, filter_min, top_n


# ── Bar chart config ──────────────────────────────────────────────────────────
BAR_MAX_WIDTH = 30
BAR_CHAR = "█"


def build_bar(count: int, max_count: int) -> str:
    """Return a scaled ASCII bar proportional to count/max_count."""
    filled = round((count / max_count) * BAR_MAX_WIDTH)
    return BAR_CHAR * filled


def print_table(results: list[tuple[str, int]], total_words: int) -> None:
    """Pretty-print a ranked frequency table to stdout."""
    if not results:
        print("No words found.")
        return

    max_count = results[0][1]
    max_word_len = max(len(w) for w, _ in results)
    col_word = max(max_word_len, 4)  # min width = len("Word")

    # Header
    print()
    print(f"  {'#':>4}  {'Word':<{col_word}}  {'Count':>6}  {'%':>6}  Chart")
    print(f"  {'-'*4}  {'-'*col_word}  {'-'*6}  {'-'*6}  {'-'*BAR_MAX_WIDTH}")

    # Rows
    for rank, (word, count) in enumerate(results, start=1):
        pct = (count / total_words) * 100
        bar = build_bar(count, max_count)
        print(f"  {rank:>4}  {word:<{col_word}}  {count:>6}  {pct:>5.1f}%  {bar}")

    print()


def print_summary(total: int, unique: int, shown: int, min_count: int) -> None:
    """Print a short stats summary above the table."""
    print(f"\n── Word Frequency Counter ──────────────────────")
    print(f"  Total tokens  : {total:,}")
    print(f"  Unique words  : {unique:,}")
    print(f"  Showing       : top {shown} (min count: {min_count})")
    print(f"────────────────────────────────────────────────")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Count word frequencies in text (stdin or interactive).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python counter.py --top 20
  python counter.py --top 10 --min-count 3
  python counter.py --stopwords
  cat speech.txt | python counter.py --top 25 --stopwords
        """,
    )
    parser.add_argument(
        "--top", "-t",
        type=int,
        default=20,
        metavar="N",
        help="Show top N words (default: 20)",
    )
    parser.add_argument(
        "--min-count", "-m",
        type=int,
        default=1,
        dest="min_count",
        metavar="N",
        help="Only show words appearing at least N times (default: 1)",
    )
    parser.add_argument(
        "--stopwords", "-s",
        action="store_true",
        help="Filter out common English stopwords",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    # Read from stdin (pipe) or prompt the user
    if not sys.stdin.isatty():
        text = sys.stdin.read()
    else:
        print("Paste your text below, then press Enter twice (Ctrl+D on Unix / Ctrl+Z on Windows):")
        lines = []
        try:
            while True:
                line = input()
                lines.append(line)
        except EOFError:
            pass
        text = "\n".join(lines)

    if not text.strip():
        print("Error: no text provided.", file=sys.stderr)
        sys.exit(1)

    # Analyse
    stopwords = STOPWORDS if args.stopwords else None
    counts = count_words(text, stopwords=stopwords)
    total_words = sum(counts.values())
    unique_words = len(counts)

    if args.min_count > 1:
        counts = filter_min(counts, args.min_count)

    results = top_n(counts, n=args.top)

    # Output
    print_summary(total_words, unique_words, len(results), args.min_count)
    print_table(results, total_words)


if __name__ == "__main__":
    main()
