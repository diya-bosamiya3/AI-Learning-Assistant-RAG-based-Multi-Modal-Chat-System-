import chromadb
from chromadb.utils import embedding_functions
import uuid
# Initialize Chroma client
chroma_client = chromadb.Client()

# Use sentence-transformer model
embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# Create / get collection
collection = chroma_client.get_or_create_collection(
    name="study_material",
    embedding_function=embedding_function
)


def chunk_text(text, chunk_size=500):
    chunks = []
    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i + chunk_size])
    return chunks


# def store_embeddings(chunks):
#     ids = [f"id_{i}" for i in range(len(chunks))]

#     collection.add(
#         documents=chunks,
#         ids=ids
#     )
def store_embeddings(chunks):
    ids = [str(uuid.uuid4()) for _ in chunks]

    collection.add(
        documents=chunks,
        ids=ids
    )

def clear_collection():
    data = collection.get()

    if data["ids"]:
        collection.delete(ids=data["ids"])