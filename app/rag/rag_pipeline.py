async def retrieve_relevant_chunks(vectorstore, query):
    docs = vectorstore.similarity_search(query, k=5)
    return "\n".join([doc.page_content for doc in docs])