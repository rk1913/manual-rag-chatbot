import uuid

from embedding import Embedding
from vectordb import vectorstore


def chunk_text(text, chunk_size=500):
    chunks = []

    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i + chunk_size])

    return chunks


embedding = Embedding()
db = vectorstore()

print("=" * 50)
print("DOCUMENT INGESTION")
print("=" * 50)

document = input("Paste your document:\n\n")

chunks = chunk_text(document)

for chunk in chunks:
    embedding_vector = embedding.embed(chunk)

    db.add(
        ids=[str(uuid.uuid4())],
        documents=[chunk],
        embeddings=[embedding_vector]
    )

print(f"\n✅ Indexed {len(chunks)} chunks successfully!")