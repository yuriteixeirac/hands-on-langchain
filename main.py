from pprint import pprint

from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage


def main():
    model = init_chat_model("ollama:llama3.2:3b")

    messages = []
    messages.append(HumanMessage("Olá, como você está?"))

    response = model.invoke(messages)

    messages.append(response.content)

    messages.append(HumanMessage("Pode construir uma função de sequência fibonacci?"))

    response = model.invoke(messages)

    print(response.content)


if __name__ == "__main__":
    main()
