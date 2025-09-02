from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI
#from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
load_dotenv()

def main():
    print("Hello from langchain!")
    #print(os.environ.get("OPENAI_API_KEY"))
    information = """
Elon Reeve Musk FRS (/ˈiːlɒn/ EE-lon; born June 28, 1971) is an international businessman and entrepreneur known for his leadership of Tesla, SpaceX, X (formerly Twitter), and the Department of Government Efficiency (DOGE). Musk has been the wealthiest person in the world since 2021; as of May 2025, Forbes estimates his net worth to be US$424.7 billion.

Born to a wealthy family in Pretoria, South Africa, 
Musk emigrated in 1989 to Canada; he had obtained Canadian citizenship at birth through his Canadian-born mother. He received bachelor's degrees in 1997 from the University of Pennsylvania in Philadelphia, United States, before moving to California to pursue business ventures. In 1995, Musk co-founded the software company Zip2. Following its sale in 1999, he co-founded X.com, an online payment company that later merged to form PayPal, which was acquired by eBay in 2002. That year, Musk also became an American citizen.
"""
    summary_template = """ 
given the information {information} about a person I want you to create:
1. A short summary
2. two interesting facts about them
"""
    summary_prompt_template = PromptTemplate(
        input_variables=["information"], template=summary_template
    )

    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",   # fast + cheap
        temperature=0,
        google_api_key=os.environ.get("GOOGLE_API_KEY")
    )

    # llm = ChatOllama(temperature=0, model="gemma3:270m")
    chain = summary_prompt_template | llm   #pipe is used to create a chain in between input and output componenent
    response = chain.invoke(input={"information" : information})
    print(response.content)


if __name__ == "__main__":
    main()
