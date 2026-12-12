from inspect import signature

from swarmauri_vectorstore_local_tfidf import TfidfVectorStore

print(signature(TfidfVectorStore.add_document))
