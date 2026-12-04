#!/usr/bin/env python3
"""Which AI vendors do SaaS companies name on their published subprocessor lists? Standard library only.

  python3 analysis.py                 # AI vendor ranking from data/vendor_company_counts.csv
  python3 analysis.py --top 25        # every vendor, top 25
  python3 analysis.py --pairs         # the 2,500 pair sample: services and processing countries of AI vendors

data/vendor_company_counts.csv counts every listed company and vendor pair SpecStream read from 6,692 public
trust centers and subprocessor pages between November 11 and December 3, 2026 (vendors named by 10 or more companies).
"""
from __future__ import annotations

import argparse
import collections
import csv
from pathlib import Path

HERE = Path(__file__).parent
AI_VENDORS = ["Anthropic", "OpenAI", "OpenRouter", "ElevenLabs", "xAI", "Mistral AI", "Deepgram", "Google Gemini", "Perplexity",
              "Groq", "Firecrawl", "Exa", "AssemblyAI", "Tavily", "fal.ai", "Google Vertex AI", "Fireworks AI", "Voyage AI",
              "Pinecone", "LangChain", "Replicate", "Cartesia", "DeepSeek", "Cohere", "Together AI", "Jina AI", "Baseten",
              "Moonshot AI", "Cerebras", "DeepInfra", "Hugging Face", "Black Forest Labs", "Z.ai", "Parallel", "MiniMax"]


def counts() -> dict[str, int]:
    with open(HERE / "data" / "vendor_company_counts.csv", newline="") as fh:
        return {r["Vendor"]: int(r["Companies naming it"]) for r in csv.DictReader(fh)}


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--top", type=int, help="rank every vendor instead of the AI vendors")
    p.add_argument("--pairs", action="store_true", help="summarize the pair sample")
    a = p.parse_args()
    c = counts()
    if a.pairs:
        with open(HERE / "data" / "subprocessor_pairs_sample.csv", newline="") as fh:
            rows = [r for r in csv.DictReader(fh) if r["Vendor"] in AI_VENDORS]
        print(f"{len(rows)} AI vendor pairs in the 2,500 pair sample")
        where = collections.Counter(x.strip() for r in rows for x in r["Processed in"].split(",") if x.strip())
        print("Processed in:", ", ".join(f"{k} {v}" for k, v in where.most_common(8)))
        svc = collections.Counter(r["Service"].strip() for r in rows if r["Service"].strip())
        print("Services named:", "; ".join(f"{k} ({v})" for k, v in svc.most_common(8)))
        return
    if a.top:
        ranked = sorted(c.items(), key=lambda kv: -kv[1])[: a.top]
    else:
        ranked = sorted(((v, c[v]) for v in AI_VENDORS if v in c), key=lambda kv: -kv[1])
    w = max(len(k) for k, _ in ranked)
    for i, (k, v) in enumerate(ranked, 1):
        print(f"{i:>3}. {k:<{w}} {v:>6,}")
    if not a.top:
        print(f"\nAnthropic leads OpenAI by {c['Anthropic'] - c['OpenAI']:,} companies ({c['Anthropic']:,} against {c['OpenAI']:,}).")


if __name__ == "__main__":
    main()
