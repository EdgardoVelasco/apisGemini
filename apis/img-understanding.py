from google import genai
from dotenv import load_dotenv
from pathlib import Path
from google.genai.types import Part

#carga api key gemini
load_dotenv()

client = genai.Client()

uploaded_img=client.files.upload(file=Path("apis\img.png"))

contents=[
    "Describe el contenido de esta imagen",
    Part.from_uri(file_uri=uploaded_img.uri, mime_type=uploaded_img.mime_type)
]

resp = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=contents
)
print(resp.text)
