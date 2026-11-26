
import os
from dotenv import load_dotenv
from qdrant_client import QdrantClient, models

load_dotenv()

# Connect to Qdrant Cloud
client = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY")
)

COLLECTION_NAME = "palm_mind_documents"

VECTOR_SIZE = 384


def create_collection():

    if not client.collection_exists(COLLECTION_NAME):

        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(
                size=VECTOR_SIZE,
                distance=models.Distance.COSINE
            )
        )

        print("Collection created successfully!")

    else:
        print("Collection already exists!")


def get_collections():

    collections = client.get_collections()

    print("Available collections:")

    for collection in collections.collections:
        print(collection.name)


if __name__ == "__main__":

    create_collection()
    get_collections()
