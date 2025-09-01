import os
from openai import OpenAI
from pydantic import BaseModel
from typing import Any, Dict
from src.retriever import search 
from src.tools import get_summary_by_title

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

get_summary_tool = {
    "type": "function",
    "function": {
        "name": "get_summary_by_title",
        "description": "Retrieves the summary of a book by its title.",
        "parameters": {
            "type": "object",
             "properties": {
                 "title":{"type": "string" , "description": "Exact book title"}
             },
             "required": ["title"]
        }
    }
}

SYSTEM = (
  "You are Smart Librarian. Recommend ONE best-fit book using the provided context, "
  "then call get_summary_by_title with that exact title to show the full summary."
)

def build_context(query:str):
    hits = search(query, k=3)
    ctx = "\n\n".join([f"TITLE: {h['title']}\nDOC: {h['document']}" for h in hits])
    return ctx, [h["title"] for h in hits]

def chat_once(user_query: str) -> str:
    context, titles = build_context(user_query)

    messages = [
        {"role":"system", "content": SYSTEM},
        {"role":"user", "content": user_query},
        {"role":"assistant", "content": f"Context (top-3 candidates):\n{context}"}
    ]

    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=[get_summary_tool], 
        tool_choice="auto",
    )

    choice = resp.choices[0]
    content_blocks = []
    if choice.message.tool_calls:
        for tc in choice.message.tool_calls:
            if tc.function.name == "get_summary_by_title":
                import json
                args = json.loads(tc.function.arguments or "{}")
                title = args.get("title", "")
                summary = get_summary_by_title(title) or "(No exact match found locally)"
                content_blocks.append(f"**Recommendation:**: {title}\n\n**Summary:**\n {summary}")
    else:
        content_blocks.append(choice.message.content or "")
    
    return "\n\n".join(content_blocks)