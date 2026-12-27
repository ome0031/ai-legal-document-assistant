from pathlib import Path
import chromadb

CHROMA_DB_DIR = Path(__file__).resolve().parents[1] / "chroma_db"

client = chromadb.PersistentClient(path=str(CHROMA_DB_DIR))

collection = client.get_or_create_collection(name="legal_documents")


def store_document_chunks(document_id, filename, chunks, embedding_model):

    embeddings = embedding_model.embed_documents(chunks)

    chunk_ids = [f"doc-{document_id}-chunk-{index}" for index in range(len(chunks))]

    collection.upsert(
        ids=chunk_ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=[
            {
                "document_id": str(document_id),
                "filename": filename,
                "chunk_index": index,
            }
            for index in range(len(chunks))
        ],
    )

    return len(chunks)



def search_similar_chunks(
    question,
    embedding_model,
    document_id,
    number_of_results=3
):

    # Convert the question into an embedding
    question_embedding = embedding_model.embed_query(question)

    # Search only inside the selected document
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=number_of_results,
        where={"document_id": str(document_id)}
    )

    return results

