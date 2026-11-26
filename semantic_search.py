
from embeddings import generate_embeddings
from qdrant_connection import client, COLLECTION_NAME


def semantic_search(query: str, limit: int = 5):

    if not query or not query.strip():
        raise ValueError("Search query cannot be empty")

    # Generate embedding for the question
    query_embedding = generate_embeddings([query])[0]

    # Search in Qdrant
    response = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_embedding.tolist(),
        limit=limit,
        with_payload=True
    )

    results = []

    for point in response.points:

        payload = point.payload or {}

        text = payload.get("text", "")

        if not text.strip():
            continue

        results.append({
            "document_id": payload.get("document_id"),
            "filename": payload.get("filename", "Unknown"),
            "chunk_index": payload.get("chunk_index"),
            "text": text.strip(),
            "similarity_score": round(float(point.score), 4)
        })

    return results


if __name__ == "__main__":

    print("===== PALM MIND AI =====")

    question = input("\nEnter your question: ")

    try:

        results = semantic_search(question, limit=5)

        print("\n===== SEARCH RESULTS =====")

        if not results:
            print("No matching documents found.")

        for i, result in enumerate(results, start=1):

            print(f"\nResult {i}")
            print("---------------------------")
            print("Filename:", result["filename"])
            print("Chunk Index:", result["chunk_index"])
            print("Text:", result["text"])
            print("Similarity Score:", result["similarity_score"])

    except Exception as e:
        print("Search failed:", str(e))
