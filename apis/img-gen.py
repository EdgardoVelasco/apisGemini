from google import genai
from dotenv import load_dotenv

#carga api key gemini
load_dotenv()

client = genai.Client()
print("Image generation api gemini".center(45,"*"))
prompt=input("describe: ")
resp = client.models.generate_content(
    model="gemini-2.5-flash-image-preview",
    contents=prompt,
    config={"response_modalities": ["image"]}
)

with open("output.png","wb") as f:
    f.write(resp.candidates[0].content.parts[0].inline_data.data)
