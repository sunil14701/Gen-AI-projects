from langchain.chains import LLMChain, SequentialChain
from langchain.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
import os
import yaml

# Load secrets from YAML
with open("secrets.yaml", "r") as f:
    secrets = yaml.safe_load(f)
gemini_api_key = secrets["gemini_API_key"]
os.environ["GOOGLE_API_KEY"] = gemini_api_key

# Initialize Gemini LLM
# llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.6)
llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0.6)


def generate_restaurant_name_and_items(cuisine):
    """
    input: 
        cuisine: str

    response 
    {
        "restaurant_name": "Curry Delight",
        "menu": "Samosa, Paneer tikka, Naan",
    } 
    """

    # Step 1: Prompt for restaurant name
    cuisine_prompt = ChatPromptTemplate.from_template(
        "Give me a fancy name of a restaurant that serves {cuisine} food. Only one name."
    )
    cuisine_chain = LLMChain(
        llm=llm,
        prompt=cuisine_prompt,
        output_key="restaurant_name"  # 🔑 important for chaining
    )

    # Step 2: Prompt for generating menu based on restaurant name
    menu_prompt = ChatPromptTemplate.from_template(
        "List 5 popular food items served at a restaurant named {restaurant_name}. return comma separted string only."
    )
    menu_chain = LLMChain(
        llm=llm,
        prompt=menu_prompt,
        output_key="menu"
    )

    # Step 3: Combine chains using SequentialChain: multiple i/p and o/p
    chain = SequentialChain(
        chains=[cuisine_chain, menu_chain],
        input_variables=["cuisine"],
        output_variables=["restaurant_name", "menu"],
        verbose=False
    )

    # Step 4: Run the chain
    output = chain.invoke({"cuisine": cuisine})


    return output

if __name__ == "__main__":
    print(generate_restaurant_name_and_items("Italian"))