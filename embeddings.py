from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def generate_embeddings(text_chunks: list[str]):
    if not text_chunks:
        return []

    embeddings = model.encode(
        text_chunks,
        convert_to_numpy=True,
        show_progress_bar=False
    )

    return embeddings