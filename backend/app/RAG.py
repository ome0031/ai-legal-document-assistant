from app.embedding_service import get_embedding_model
from app.vector_store import search_similar_chunks
from app.llm import generate_answer


def ask_question(question, document_id, number_of_results=3):

    # Step 1: Load embedding model
    embedding_model = get_embedding_model()

    # Step 2: Retrieve chunks from the selected document
    results = search_similar_chunks(
        question=question,
        embedding_model=embedding_model,
        document_id=document_id,
        number_of_results=number_of_results,
    )

    # Step 3: Extract retrieved chunks
    retrieved_chunks = results["documents"][0]

    # Step 4: Extract source metadata
    retrieved_metadata = results["metadatas"][0]

    # Step 5: Combine chunks into context
    context = "\n\n".join(retrieved_chunks)

    # Step 6: Generate answer
    answer = generate_answer(question, context)

    # Step 7: Prepare source information
    sources = []

    for metadata in retrieved_metadata:
        sources.append(
            {
                "filename": metadata["filename"],
                "document_id": metadata["document_id"],
                "chunk_index": metadata["chunk_index"],
            }
        )

    return {
        "question": question,
        "document_id": document_id,
        "answer": answer,
        "sources": sources,
    }
