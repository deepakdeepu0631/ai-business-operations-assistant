
import os
import time
from google.genai.errors import ServerError
import json
from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)


# Function 1: Connect to Gemini

def ask_gemini(prompt):
    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )
            return response.text

        except ServerError as error:
            if attempt == 2:
                raise

            print(f"Gemini temporarily unavailable. Retry {attempt + 1}/2...")
            time.sleep(2 * (attempt + 1))


# Function 2: Analyse overall business performance
def analyze_business_with_ai(analysis_result):

    business_data = json.dumps(analysis_result, indent=2)

    prompt = f"""
    You are an expert business analyst.

    Analyse the following business data:

    {business_data}

    Explain:
    1. Overall business performance.
    2. Most profitable and least profitable products.
    3. Expense and profit margin observations.
    4. Three practical recommendations to improve profit.

    Use simple language.
    Use only the information provided.
    Do not invent missing business data.
    """

    return ask_gemini(prompt)


# Function 3: Answer business questions
def answer_business_question(question, analysis_result):

    business_data = json.dumps(analysis_result, indent=2)

    prompt = f"""
    You are an AI Business Assistant.

    Here is the business data:

    {business_data}

    The business owner asks:
    {question}

    Answer the question using the provided business data.

    Instructions:
    1. Currency is not specified in the data. Never assume a currency.
   Do not use $, ₹, €, £, or any currency symbol.
   Display amounts as plain numbers only.
    2. Give a clear and simple answer.
    3. Use actual numbers from the data when relevant.
    4. Do not invent facts or missing information.
    5. If the data does not contain the answer, say so.
    6. Give practical suggestions when useful.

    """

    return ask_gemini(prompt)
