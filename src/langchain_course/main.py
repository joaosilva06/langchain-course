from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

load_dotenv()


def main():
    print("Hello from langchain")
    info = """
    É UM NOVO DIA para Peter Parker. A combater o crime a tempo inteiro como Homem-Aranha num mundo que já não se lembra dele, e perante a pressão de ver os seus amigos de longa data seguirem em frente sem ele, Peter enfrenta uma mudança que poderá estar para além do seu controlo. Mas essa transformação poderá também ser a única forma de travar uma nova e chocante ameaça à cidade e às pessoas que ama: um poderoso vilão que ninguém consegue sequer ver.
    """
    summary_template = """
    Given the information {info} I gave you, I want you to tell me what is that about and what is the goal
    """

    summary_prompt_template = PromptTemplate(
        input_variables=["info"], template=summary_template
    )

    llm = ChatOpenAI(temperature=0, model="gpt-5")
    llmLocal = ChatOllama(temperature=0, model="gemma3")

    chain = summary_prompt_template | llmLocal
    response = chain.invoke(input={"info": info})

    print(response.content)


if __name__ == "__main__":
    main()
