"""Tiny local retrieval demo over synthetic hospital policies; no external services."""
from pathlib import Path
import re
DOCS=Path(__file__).parent/"policies"
def tokens(s): return set(re.findall(r"[a-z]+",s.lower()))-{"the","and","for","what","how","where","does","can","you"}
def answer(question):
    q=tokens(question); ranked=[]
    for p in sorted(DOCS.glob("*.md")):
        body=p.read_text(encoding="utf-8"); score=len(q & tokens(body))
        ranked.append((score,p,body))
    ranked.sort(key=lambda x:x[0],reverse=True)
    if not ranked or ranked[0][0]<2 or (len(ranked)>1 and ranked[0][0]==ranked[1][0]):
        return "Insufficient or ambiguous policy evidence. Please consult the policy owner."
    score,p,body=ranked[0]
    return f"{body.strip()}\\nSource: policies/{p.name} (lexical overlap={score})"
if __name__ == "__main__": print(answer(input("Policy question: ")))
