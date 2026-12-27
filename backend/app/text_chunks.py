from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_text_into_chunks(text):

    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
        separators=["\n\n", "\n", " ", ""]
    )

    # Divide the document into chunks
    chunks = splitter.split_text(text)

    return chunks