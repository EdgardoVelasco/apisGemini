from google import genai
from dotenv import load_dotenv

#carga api key gemini
load_dotenv()

client = genai.Client()

print("Speech generation".center(45,"*"))
prompt=input("input: ")

resp = client.models.generate_content(
    model="gemini-2.5-pro-preview-tts",
    contents=prompt,
    config={"response_modalities": ["audio"]}
)
audio_bytes = resp.candidates[0].content.parts[0].inline_data.data
with open("voz.mp3","wb") as f: f.write(audio_bytes)
