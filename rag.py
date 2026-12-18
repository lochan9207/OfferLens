import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def _embed(client, texts):
    r = client.models.embed_content(model="gemini-embedding-001", contents=texts)
    v = np.array([e.values for e in r.embeddings])
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def retrieve(clauses, client, top=2):
    path = os.path.join(HERE, "sources.txt")
    with open(path, encoding="utf-8") as f:
        chunks = [c.strip() for c in f.read().split("\n\n") if c.strip()]
    queries = [" ".join(group) for group in clauses.values()]
    scores = _embed(client, queries) @ _embed(client, chunks).T
    picked = []
    for row in scores:
        for i in row.argsort()[::-1][:top]:
            if chunks[i] not in picked:
                picked.append(chunks[i])
    return picked