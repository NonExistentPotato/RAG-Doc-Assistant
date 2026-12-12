from sentence_transformers import SentenceTransformer


# Load a pre-trained SentenceTransformer model
model = SentenceTransformer('sentence-transformers/all-mpnet-base-v2')

# sentences = ["An apple a day keeps the doctor away.",
#                 "Eating an apple daily keeps you healthy.",
#                 "An orange a day keeps you annoying."]

# embeddings = model.encode(sentences)
# print(embeddings.shape)

# similarities = model.similarity(embeddings, embeddings)
# print(similarities)


chunks = ["Java is widely used for backend development.",
            "Python supports machine learning and data science.",
            "The weather forecast predicts heavy rain tomorrow."]
query = "Which programming language is commonly used to build server-side applications?"

embeddings_c = model.encode(chunks)
print(embeddings_c.shape)

embeddings_q = model.encode(query)
print(embeddings_q.shape)

similarities = model.similarity(embeddings_c, embeddings_q)
print(similarities)