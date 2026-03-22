from retrieval.retriever import Retriever
from generation.generator import Generator

retriever = Retriever()
generator = Generator()

query = "What is the transformer architecture?"

context = retriever.retrieve(query)

answer = generator.generate_answer(query, context)

print("\nFINAL ANSWER:\n")
print(answer)