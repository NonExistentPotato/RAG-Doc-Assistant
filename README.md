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
|   `-- embedding_exp.py
|-- test/
|   `-- chunk_test.py
|-- README.md
`-- .gitignore
```

## Prerequisites

- Python 3.10 or newer
- [Ollama](https://ollama.com/) (required once local answer generation is implemented)
- Internet access on the first run to download the embedding model

## Setup

Create and activate a virtual environment on Windows:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install the Python dependencies:

```powershell
pip install pypdf sentence-transformers chromadb pytest
```

The embedding model is downloaded automatically when the application first loads it.

Install and start Ollama separately, then pull a model you want to use. For example:

```powershell
ollama pull llama3.2
ollama serve
```

## Run the current application

From the project root:

```powershell
python -m src.main
```

The script reads the PDF in `data/`, extracts and chunks its text, validates the chunks, loads `sentence-transformers/all-mpnet-base-v2`, and prints the resulting embedding shape.


## Run tests

```powershell
pytest
```

The existing tests verify that chunking preserves the original text and does not exceed the configured chunk size.


## Roadmap

- [x] Extract text from PDF files
- [x] Split text into fixed-size word-boundary chunks
- [x] Generate embeddings with Sentence Transformers
- [ ] Add ChromaDB collections
- [ ] Implement query embedding and similarity search
- [ ] Retrieve relevant document context
- [ ] Connect retrieved context to an Ollama model
- [ ] Add a command-line or web interface
- [ ] Support multiple PDF documents

## Development notes

- Reuse the same embedding model for documents and questions.
- Keep chunk metadata such as source file, page number, and chunk index.
- Do not send document text or embeddings to external services if local-only processing is required.
- Use a separate collection or metadata filter when indexing multiple documents.
