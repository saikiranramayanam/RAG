from fastapi import FastAPI
from pydantic import BaseModel

from retrieval.retriever import Retriever
from generation.generator import Generator

app = FastAPI()

retriever = Retriever()
generator = Generator()


class QueryRequest(BaseModel):
    query: str


@app.post("/query")
def query_rag(request: QueryRequest):

    query = request.query

    # Step 1: Retrieve context
    retrieved_items = retriever.retrieve(query)

    # Step 2: Generate answer
    answer = generator.generate_answer(query, retrieved_items)

    # Step 3: Prepare sources
    sources = []

    for item in retrieved_items:
        sources.append({
            "content": item["content"],
            "type": item["type"],
            "page": item["page"]
        })

    return {
        "query": query,
        "answer": answer,
        "sources": sources
    }