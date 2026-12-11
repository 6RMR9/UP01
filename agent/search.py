from pathlib import Path

import numpy as np

MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

_chunks = None
_model = None
_chunk_embeddings = None


def load_chunks():
    """Читает чанки из папки chunks и возвращает список словарей с метаданными."""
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


def load_model():
    """Загружает embedding-модель один раз за запуск программы."""
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer(MODEL_NAME)
    return _model


def build_index():
    """Считает эмбеддинги всех чанков один раз и сохраняет их в словарях."""
    global _chunks, _chunk_embeddings
    if _chunks is None:
        _chunks = load_chunks()
    if _chunk_embeddings is None:
        model = load_model()
        texts = [chunk["text"] for chunk in _chunks]
        _chunk_embeddings = model.encode(texts, normalize_embeddings=True)
        for chunk, vector in zip(_chunks, _chunk_embeddings):
            chunk["embedding"] = vector.tolist()
    return _chunks, _chunk_embeddings


def _search_embeddings(question, k):
    chunks, chunk_embeddings = build_index()
    model = load_model()
    query_embedding = model.encode(question, normalize_embeddings=True)
    scores = np.dot(chunk_embeddings, query_embedding).tolist()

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


def _search_tfidf(question, k):
    """Резервный поиск, если embedding-модель недоступна."""
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity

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


def search(question, k=3):
    """Ищет ближайшие чанки по смыслу. При недоступной модели использует TF-IDF."""
    try:
        return _search_embeddings(question, k)
    except (ImportError, OSError, RuntimeError):
        return _search_tfidf(question, k)
