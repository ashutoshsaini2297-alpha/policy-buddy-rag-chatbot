# Policy Buddy — Hospital Policy Retrieval Prototype

**Course:** Prompt Engineering, AI & ML for Healthcare Managers | MBA Healthcare Management  
**Purpose:** Demonstrate retrieval and abstention over a small synthetic hospital policy collection.

## Run
```bash
python -m unittest -v
python demo.py
```

Ask a question such as “Where is the OPD registration counter?” The demo ranks local Markdown policies by lexical overlap and returns the selected source. Unsupported or tied questions should abstain.

## What this is—and is not
This is a lightweight lexical retrieval baseline, not vector search, embedding-based retrieval, an LLM-powered RAG application, or a deployed chatbot. Policy files are synthetic examples.

## Academic extension
Build a test set with paraphrases, synonyms, multi-hop questions, conflicting policy versions and out-of-scope questions. Measure Recall@k, MRR, citation correctness, answer faithfulness and abstention quality. Add policy owner, effective date and version metadata before using any real policy corpus.
