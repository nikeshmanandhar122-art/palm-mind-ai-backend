def fixed_size_chunking(
        text: str,
        chunk_size: int =100,
        overlap: int = 20
)-> list[str]:
    if chunk_size <=0:
        raise ValueError("Chunk size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "overlap must be non-negative and smaller than chunk size"
        )
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap

    return chunks


def recursive_chunking(
    text: str,
    chunk_size: int = 100,
    overlap: int = 20
) -> list[str]:

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid overlap")

    separators = ["\n\n", "\n", ". ", " ", ""]

    def split_text(
        current_text: str,
        separator_index: int = 0
    ) -> list[str]:

        if not current_text.strip():
            return []

        if len(current_text) <= chunk_size:
            return [current_text]

        if separator_index >= len(separators):
            return fixed_size_chunking(
                current_text, chunk_size, overlap
            )

        separator = separators[separator_index]

        if separator == "":
            return fixed_size_chunking(
                current_text, chunk_size, overlap
            )

        if separator not in current_text:
            return split_text(current_text, separator_index + 1)

        parts = current_text.split(separator)

        # Preserve the separator in the text
        parts = [
            part + separator for part in parts[:-1]
        ] + [parts[-1]]

        chunks = []

        for part in parts:
            if not part.strip():
                continue

            if len(part) > chunk_size:
                chunks.extend(
                    split_text(part, separator_index + 1)
                )
            else:
                chunks.append(part)

        return chunks

    # First, split using the preferred separators
    parts = split_text(text)

    # Then merge smaller pieces into chunks
    final_chunks = []
    current_chunk = ""

    for part in parts:

        if not current_chunk:
            current_chunk = part
            continue

        if len(current_chunk) + len(part) <= chunk_size:
            current_chunk += part

        else:
            final_chunks.append(current_chunk.strip())

            current_chunk = (
                current_chunk[-overlap:] + part
                if overlap > 0
                else part
            )

            # Handle a part that exceeds the remaining space
            if len(current_chunk) > chunk_size:
                extra_chunks = fixed_size_chunking(
                    current_chunk, chunk_size, overlap
                )
                final_chunks.extend(extra_chunks[:-1])
                current_chunk = extra_chunks[-1]

    if current_chunk.strip():
        final_chunks.append(current_chunk.strip())

    return final_chunks

