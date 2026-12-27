from app.embedding_service import get_embedding_model
from app.vector_store import search_similar_chunks
from app.llm import generate_answer


def ask_question(question, number_of_results=3):

    embedding_model = get_embedding_model()

    results = search_similar_chunks(question, embedding_model, number_of_results)

    retrieved_chunks = results["documents"][0]

    retrieved_metadata = results["metadatas"][0]

    context = "\n\n".join(retrieved_chunks)

    answer = generate_answer(question, context)

    sources = []

    for metadata in retrieved_metadata:
        sources.append(
            {
                "filename": metadata["filename"],
                "document_id": metadata["document_id"],
                "chunk_index": metadata["chunk_index"],
            }
        )

    return {"question": question, "answer": answer, "sources": sources}
