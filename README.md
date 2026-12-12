# RAG Document Assistant

A local Retrieval-Augmented Generation (RAG) project for asking questions about PDF documents. The project uses a Sentence Transformers embedding model to convert document chunks and queries into vectors, ChromaDB to store and search those vectors, and Ollama to generate answers from the retrieved context.

## Technology stack

- **Python** - Application logic
- **PyPDF** - PDF text extraction
- **Sentence Transformers** - Text embeddings
- **all-mpnet-base-v2** - Embedding model
- **Hugging Face** - Hosts the pretrained embedding model files
- **ChromaDB** - Local vector storage and similarity search
- **Ollama** - Local large language model inference
- **pytest** - Unit testing

## How it works

1. Load a PDF document.
2. Extract text from each page.
3. Split the text into overlapping or fixed-size chunks at word boundaries.
4. Generate embeddings for each chunk with `sentence-transformers/all-mpnet-base-v2`.
5. Store chunk text and embeddings in ChromaDB.
6. Embed a user's question with the same model.
7. Retrieve the most relevant chunks from ChromaDB.
8. Provide the retrieved context and question to an Ollama model to generate an answer.

## Project status

The PDF extraction, word-boundary chunking, reconstruction validation, embedding model loading, and chunk embedding stages are currently implemented. ChromaDB storage, question embedding, document retrieval, and Ollama answer generation are planned for the next stages.

## Project structure

```text
RAG-Doc-Assistant/
|-- data/
|   `-- Software_Engineer_Switch_Resume_Template.pdf
|-- src/
|   |-- main.py
|   |-- embeddings.py
|-- test/
|   `-- chunk_test.py
|-- README.md
`-- .gitignore
```
