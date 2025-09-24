from google.genai.types import Schema, Type
from google import genai
from dotenv import load_dotenv
#carga api key gemini
load_dotenv()

client = genai.Client()

schema = Schema(type=Type.OBJECT, properties={
  "tema": Schema(type=Type.STRING),
  "puntos": Schema(type=Type.ARRAY, items=Schema(type=Type.STRING))
})

resp = client.models.generate_content(
  model="gemini-2.5-pro",
  contents="Explica Observabilidad en 3 bullets",
  config={"response_mime_type":"application/json","response_schema":schema}
)

print(resp.text)

