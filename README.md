# David Baker Knowledge Base

Structured Q&A knowledge base for **David Baker** — 2024 Nobel Laureate in Chemistry, computational protein design pioneer, founder of the Institute for Protein Design at University of Washington.

## Data

- `kb.json` — structured knowledge base (8KB, machine-readable)
- Covers: identity, career timeline, key inventions (Rosetta, Top7, Foldit, RoseTTAFold, ProteinMPNN, RFdiffusion, SKYCovione), awards, Nobel Prize, principles, views on AI/pharma, quotes, related people

## Query Tool

```bash
pip install python  # 3.8+
python query.py "你的问题"
```

**Examples:**

```bash
python query.py "Baker怎么看待AlphaFold"
python query.py "RFdiffusion解决了什么问题"
python query.py "Nobel奖他是什么反应"
python query.py "de novo设计还剩下什么问题"
python query.py "AI制药的瓶颈在哪里"
python query.py "Top7是什么"
```

## KB Structure

```
kb.json
├── identity         # basic info, citations, companies
├── education        # Harvard → Berkeley → UCSF
├── career_timeline  # 1962–2024
├── key_inventions   # Rosetta, Top7, Foldit, RoseTTAFold, ProteinMPNN, RFdiffusion, SKYCovione
├── awards
├── nobel_prize
├── principles       # 7 core principles
├── views            # on AI/pharma, remaining problems
├── quotes           # 12 signature quotes
└── related_people  # Jumper, Hassabis, Kuhlman, etc.
```

## Sources

- Nobel Prize interviews (nobelprize.org)
- UW Magazine, Nature, Science papers
- TED Talk 2019
- User-compiled david-baker.md

## License

CC BY 4.0
