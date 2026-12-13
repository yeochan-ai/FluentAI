import os 
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def analyze_with_ai(sentence):
    prompt = f"""
    You are a professinal English tutor.
    
    Analyze the following English sentence:
    
    {sentence}

    Provide:
    1. Grammar correction
    2. Natural English expression
    3. Explanation in Korean
    """

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    return response.text


if __name__ == "__main__":
    print(analyze_with_ai("I goes to school yesterday."))