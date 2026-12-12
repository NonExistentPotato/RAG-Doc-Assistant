from sentence_transformers import SentenceTransformer
import torch
import torch.nn as nn

def load_embedding_model():
    # Load a pre-trained SentenceTransformer model
    model = SentenceTransformer('sentence-transformers/all-mpnet-base-v2')
    return model


def embed_chunks(model, chunks):
    text = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(text)
    return embeddings

def embed_query(model, query):
    embeddings = model.encode(query)
    return embeddings

def find_cosine_similarity(embedded_chunks, embedded_query):
    embedded_chunks = torch.tensor(embedded_chunks)
    embedded_query = torch.tensor(embedded_query)

    similarities = nn.functional.cosine_similarity(embedded_chunks,embedded_query,dim=1)
    return similarities