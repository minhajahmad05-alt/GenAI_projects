from openai import OpenAI
from app_utils.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)


def chat(prompt):

    response = client.responses.create(
        model="gpt-5.5",
        input=prompt
    )

    return response.output_text