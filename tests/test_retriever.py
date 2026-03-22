from retrieval.retriever import Retriever

retriever = Retriever()

query = "What is the transformer model?"

results = retriever.retrieve(query)

print("\nRETRIEVED RESULTS:\n")

for r in results:
    print(r)