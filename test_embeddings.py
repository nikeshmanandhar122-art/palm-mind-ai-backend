from embeddings import generate_embeddings

chunks = [
    "Artificial intelligence allows machines to perform tasks.",
    "RAG combines information retrieval with language generation."
]

embeddings = generate_embeddings(chunks)

print("Total embeddings:", len(embeddings))
print("Vector dimensions:", len(embeddings[0]))
print("First embedding:", embeddings[0])