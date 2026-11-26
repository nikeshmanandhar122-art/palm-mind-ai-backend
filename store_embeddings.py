import uuid
from qdrant_client import models
from qdrant_connection import client, COLLECTION_NAME
from embeddings import generate_embeddings


def store_embeddings(chunks: list[str], filename: str, document_id: str):

    print("Chunks:", len(chunks))

    embeddings = generate_embeddings(chunks)

    print("Embeddings:", len(embeddings))
    print("First embedding type:", type(embeddings[0]))
    print("First embedding shape:", embeddings[0].shape)
    print("First embedding dimensions:", len(embeddings[0]))

    points = []

    for index, (chunk, embedding) in enumerate(zip(chunks, embeddings)):

        points.append(
            models.PointStruct(
                id=str(uuid.uuid4()),
                vector=embedding.tolist(),
                payload={
                    "document_id": document_id,
                    "filename": filename,
                    "chunk_index": index,
                    "text": chunk
                }
            )
        )

    print("Points created:", len(points))

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    return {
        "document_id": document_id,
        "filename": filename,
        "total_chunks_stored": len(points),
        "status": "Successfully stored in Qdrant"
    }