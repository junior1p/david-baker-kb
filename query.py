#!/usr/bin/env python3
"""
David Baker Knowledge Base — Query Tool
Usage: python query.py "your question about David Baker"
"""

import json
import sys
import re
from typing import Optional

def load_kb(path: str = "kb.json") -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def search_kb(kb: dict, query: str) -> list[dict]:
    """Simple keyword + section weighted search."""
    q = query.lower()
    results = []

    # identity
    for field in ["full_name", "born", "title"]:
        val = kb["identity"].get(field, "")
        if q in val.lower():
            results.append({"section": "identity", "field": field, "text": val, "weight": 2})

    # career timeline
    for year, event in kb["career_timeline"]:
        if q in event.lower() or q in year:
            results.append({"section": "timeline", "field": year, "text": f"{year}: {event}", "weight": 2})

    # inventions
    for inv in kb["key_inventions"]:
        if q in inv["name"].lower() or q in inv["description"].lower():
            results.append({
                "section": "inventions",
                "field": inv["name"],
                "text": f"{inv['name']} ({inv['year']}): {inv['description']}",
                "weight": 3
            })

    # principles
    for p in kb["principles"]:
        if q in p["title"].lower() or q in p["body"].lower():
            results.append({"section": "principles", "field": p["title"], "text": f"[{p['title']}] {p['body']}", "weight": 3})

    # quotes
    for quote in kb["quotes"]:
        if q in quote.lower():
            results.append({"section": "quotes", "field": "quote", "text": f'"{quote}"', "weight": 1})

    # views
    for key, val in kb["views"].items():
        if q in val.lower():
            results.append({"section": "views", "field": key, "text": val, "weight": 3})

    # related people
    for name, relation in kb["related_people"]:
        if q in name.lower() or q in relation.lower():
            results.append({"section": "related_people", "field": name, "text": f"{name}: {relation}", "weight": 1})

    # awards
    for award in kb["awards"]:
        if q in " ".join(award).lower():
            results.append({"section": "awards", "field": award[0], "text": f"{award[0]} — {award[1]}: {award[2] if len(award) > 2 else ''}", "weight": 2})

    # Sort by weight desc, dedupe by text
    results.sort(key=lambda x: -x["weight"])
    seen = set()
    deduped = []
    for r in results:
        if r["text"] not in seen:
            seen.add(r["text"])
            deduped.append(r)
    return deduped

def format_results(results: list[dict], top_k: int = 5) -> str:
    if not results:
        return "没有在知识库里找到相关内容。"
    out = []
    for r in results[:top_k]:
        out.append(f"[{r['section']}] {r['text']}")
    return "\n\n".join(out)

def direct_answer(query: str, kb: dict) -> Optional[str]:
    """Rule-based shortcuts for common questions."""
    q = query.lower()

    # Nobel Prize
    if any(k in q for k in ["nobel", "诺奖"]):
        np = kb["nobel_prize"]
        return (
            f"2024年诺贝尔化学奖（共同获奖：Demis Hassabis、John Jumper）\n"
            f"获奖原因：{np['citation']}\n"
            f"注：David Baker 本人接到电话时反应是'真的吗'，是他妻子先意识到的。"
            f"他原本以为会与 Steve Mayo 和 Bill DeGrado 共同获奖。"
        )

    # RFdiffusion
    if "rfdiffusion" in q or "diffusion" in q:
        for inv in kb["key_inventions"]:
            if inv["name"] == "RFdiffusion":
                return f"RFdiffusion ({inv['year']}): {inv['description']}"
        return None

    # AlphaFold
    if "alphafold" in q:
        return kb["views"]["ai_pharma_bottleneck"]

    # Top7
    if "top7" in q or "top seven" in q:
        for inv in kb["key_inventions"]:
            if inv["name"] == "Top7":
                return f"Top7 ({inv['year']}): {inv['description']}"
        return None

    # Rosetta
    if "rosetta" in q:
        for inv in kb["key_inventions"]:
            if inv["name"] == "Rosetta":
                return f"Rosetta ({inv['year']}): {inv['description']}"
        return None

    # pharma bottleneck
    if any(k in q for k in ["ai制药", "ai pharma", "瓶颈", "bottleneck"]):
        return kb["views"]["ai_pharma_bottleneck"]

    # remaining problems
    if any(k in q for k in ["剩下", "remaining", "还没解决", "下一个"]):
        return kb["views"]["remaining_problems"]

    # education/career path
    if any(k in q for k in ["怎么走到", "career path", "职业", "背景"]):
        steps = [f"{y}: {e}" for y, e in kb["career_timeline"]]
        return "职业时间线：\n" + "\n".join(steps)

    return None

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python query.py \"你的问题\"")
        print("Examples:")
        print('  python query.py "Baker怎么看待AlphaFold"')
        print('  python query.py "RFdiffusion解决了什么问题"')
        print('  python query.py "Nobel奖他是什么反应"')
        sys.exit(1)

    query = sys.argv[1]
    kb = load_kb()

    # Try direct answer first
    direct = direct_answer(query, kb)
    if direct:
        print(direct)
    else:
        results = search_kb(kb, query)
        print(format_results(results))
