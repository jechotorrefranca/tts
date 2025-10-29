import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv() 
API_KEY = os.getenv("MY_API_KEY")

client = Groq(api_key=API_KEY)


speech_file_path = "speech.wav" 
model = "playai-tts"
voice = "Chip-PlayAI"
text = """Insert your desired text here to be converted into speech."""

response_format = "wav"

response = client.audio.speech.create(
    model=model,
    voice=voice,
    input=text,
    response_format=response_format
)

response.write_to_file(speech_file_path)