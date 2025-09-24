from google import genai
from pathlib import Path
from google.genai.types import Part
from dotenv import load_dotenv
#carga api key gemini
load_dotenv()

client = genai.Client()
upload_file = client.files.upload(file=Path("apis\manual.pdf"))

contents=[
    "Resume los 3 puntos más importantes",
    Part.from_uri(
        file_uri= upload_file.uri,
        mime_type=upload_file.mime_type
    ),
]
resp = client.models.generate_content(
    model="gemini-2.0-flash-001",
    contents=contents
)
print(resp.text)
