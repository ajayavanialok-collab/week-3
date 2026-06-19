from tools import get_relevant_context
from agent import ask_model


def main():
    print("Research Assistant Started")
    print("Type exit to stop\n")

    while True:
        question = input("Ask: ")

        if question.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        context = get_relevant_context(question)

        prompt = f"""
Use the following document context to answer the question.

Context:
{context}

Question:
{question}

Answer:
"""

        answer = ask_model(prompt)

        print("\nAssistant:", answer)
        print("-" * 50)


if __name__ == "__main__":
    main()