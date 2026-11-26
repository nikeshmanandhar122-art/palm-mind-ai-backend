from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

sentences = ["I love dogs.",
             "I really like puppies.",
             "The stock market is falling."]

embeddings = model.encode(sentences)

similarity = util.cos_sim(embeddings[0],
                          embeddings[1])

print("similarity score:", similarity.item())