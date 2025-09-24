from google import genai
from dotenv import load_dotenv

#carga api key gemini
load_dotenv()

client = genai.Client()

print("Text generation api gemini".center(45,"*"))
prompt=input("input: ")

resp = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

print("+".center(45,"+"))
print("API response".center(45,"♦"))
print(resp.text)
