# import os
# from dotenv import load_dotenv
# from qdrant_client import QdrantClient

# load_dotenv()

# url = os.getenv("https://e3ac628d-edcd-4111-bd47-be501f90a221.ap-northeast-2-0.aws.cloud.qdrant.io")
# api_key = os.getenv("eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIiwic3ViamVjdCI6ImFwaS1rZXk6NTczMjE4MmQtZTU3MS00MjJmLThkYWQtNzcxMmE0YmZlY2ZiIn0.UsXHKsoGmvOjsfYS03ESj_QK3uezSCVRldFysnSsaPE")

# print("Qdrant URL:", repr(url))
# print("API key loaded:", bool(api_key))

# client = QdrantClient(
#     url=url,
#     api_key=api_key,
#     timeout=30
# )

# print("Connecting to Qdrant...")
# print(client.get_collections())

from qdrant_connection import client, COLLECTION_NAME

info = client.get_collection(COLLECTION_NAME)

print("Collection:", COLLECTION_NAME)
print("Vector configuration:", info.config.params.vectors)