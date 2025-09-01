import os, re , pathlib
import chromadb 
from chromadb.config import Settings
from chromadb.utils import embedding_functions
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY")) 

DATA = pathlib.Path(__file__).parent.parent / "data" / "book_summaries.md"
CHROMA_DIR = pathlib.Path(__file__).parent.parent / "vectorstore" / "chroma"

def parse_markdown(md: str):
    blocks = re.split(r"^## Title:\s*", md, flags=re.M)
    items = []
    for block in blocks:
        if not block.strip(): continue
        title, *rest = block.splitlines()
        summary = "\n".join(rest).strip()
        items.append({"title": title, "summary": summary})
    return items

def main():
    md = DATA.read_text(encoding="utf-8")
    items = parse_markdown(md)
    ids = [f"id-{i}" for i, _ in enumerate(items)]
    docs = [f"{it['title']}\n\n{it['summary']}" for it in items]
    metas = [{"title": it["title"]} for it in items]
    
    ef = embedding_functions.OpenAIEmbeddingFunction(
        api_key=os.getenv("OPENAI_API_KEY"),
        model_name="text-embedding-3-small"
    )

    chroma = chromadb.PersistentClient(path=str(CHROMA_DIR), settings=Settings(allow_reset=True))
    chroma.reset()
    coll = chroma.get_or_create_collection(name="books", embedding_function=ef)

    coll.add(ids=ids, documents=docs, metadatas=metas)
    print(f"Indexed {len(docs)} books into Chroma at {CHROMA_DIR}")

if __name__ == "__main__":
    main()