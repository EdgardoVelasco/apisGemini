from google import genai
from dotenv import load_dotenv

#carga api key gemini
load_dotenv()

client = genai.Client()


resp = client.models.generate_content(
    model="gemini-2.5-pro",
    contents="Explica paso a paso cómo implementar un pipeline CI/CD seguro en Kubernetes."
)
print(resp.text)


