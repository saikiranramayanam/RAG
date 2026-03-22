from retrieval.retriever import Retriever

retriever = Retriever()

test_queries = [
    "What is the transformer architecture?",
    "What does the chart show?",
    "What is the main idea of the paper?"
]

for q in test_queries:

    results = retriever.retrieve(q)

    print("\nQUERY:", q)
    print("TOP RESULT:", results[0])