import os, pathlib, chromadb
from chromadb.config import Settings
from chromadb.utils import embedding_functions

CHROMA_DIR = pathlib.Path(__file__).parent.parent / "vectorstore" / "chroma"

ef =embedding_functions.OpenAIEmbeddingFunction(
    api_key = os.getenv("OPENAI_API_KEY"),
    model_name="text-embedding-3-small"
)

_client = chromadb.PersistentClient(path=str(CHROMA_DIR), settings=Settings())
_coll = _client.get_or_create_collection("books", embedding_function=ef)

def search(query:str, k: int = 3):
    res= _coll.query(query_texts=[query], n_results=k, include=["documents", "metadatas", "distances"])
    hits = []
    for i in range(len(res["ids"][0])):
        hits.append({
            "title": res["metadatas"][0][i]["title"],
            "document": res["documents"][0][i],
            "distance": res["distances"][0][i],
        })
    return hits