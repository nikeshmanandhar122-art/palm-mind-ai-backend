
from chunking import (
    fixed_size_chunking,
    recursive_chunking
)

text = """
Artificial Intelligence is transforming
the world.

Machine Learning is a branch of
Artificial Intelligence.

Deep Learning uses neural networks.
"""

print("FIXED-SIZE CHUNKING")

chunks1 = fixed_size_chunking(
    text,
    chunk_size=50,
    overlap=10
)

for i, chunk in enumerate(chunks1):
    print(f"\nChunk {i + 1}:")
    print(chunk)


print("\n\nRECURSIVE CHUNKING")

chunks2 = recursive_chunking(
    text,
    chunk_size=50,
    overlap=10
)

for i, chunk in enumerate(chunks2):
    print(f"\nChunk {i + 1}:")
    print(chunk)
