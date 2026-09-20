def build_context(results):

    context = ""

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    for document, metadata in zip(documents, metadatas):

        context += (
            f"Source: {metadata['source']}\n"
            f"Page: {metadata['page']}\n"
            f"{document}\n\n"
        )

    return context