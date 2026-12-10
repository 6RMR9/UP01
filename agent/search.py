from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def load_chunks():
    folder = Path("chunks")
    chunks = []

    for path in sorted(folder.glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        name = path.stem
        source = name.split("_chunk_")[0] + ".txt"
        chunk_id = name.split("_chunk_")[1]
        chunks.append({
            "source": source,
            "chunk_id": chunk_id,
            "text": text,
            "file": path.name,
        })

    return chunks


def search(question, k=3):
    chunks = load_chunks()
    if not chunks:
        return []

    texts = [chunk["text"] for chunk in chunks]
    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(texts)
    question_vector = vectorizer.transform([question])
    scores = cosine_similarity(question_vector, matrix)[0]

    indexes = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
    results = []

    for index in indexes[:k]:
        if scores[index] <= 0:
            continue
        chunk = chunks[index]
        results.append({
            "score": float(scores[index]),
            "source": chunk["source"],
            "chunk_id": chunk["chunk_id"],
            "text": chunk["text"],
        })

    return results
