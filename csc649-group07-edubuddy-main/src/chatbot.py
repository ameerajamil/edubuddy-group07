
from src.retrieval import retrieve_answer
from src.model import generate_response


def chatbot_response(user_question):
    retrieved_data = retrieve_answer(user_question)

    response = generate_response(user_question, retrieved_data)

    # Use the dataset answer if OpenAI is unavailable
    if response.startswith("Sorry, the chatbot is temporarily unavailable"):
        if retrieved_data is not None:
            return retrieved_data["answer"]

    return response


if __name__ == "__main__":
    print("Academic Support Chatbot")
    print("Type 'exit' to stop the chatbot.")

    while True:
        question = input("\nYou: ")

        if question.lower() == "exit":
            print("Chatbot: Goodbye!")
            break

        answer = chatbot_response(question)
        print("\nChatbot:", answer)
