import os
from google import genai
from google.genai import types
from gtts import gTTS
from dotenv import load_dotenv

# Load env at the very top
load_dotenv()

class WaterWiseAI:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("No GEMINI_API_KEY found in environment.")
        self.client = genai.Client(api_key=api_key)
        self.model_id = 'gemini-flash-latest'

    def generate_advice(self, image_bytes, moisture, crop, temp):
        prompt = f"Expert Agronomist mode: Analyze {crop} at {moisture}% moisture and {temp}°C. Give assessment, mm plan, and a 'Voice Summary:' sentence."
        
        # Explicitly wrap bytes in a Part object (Modern SDK requirement)
        image_part = types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg")

        response = self.client.models.generate_content(
            model=self.model_id,
            contents=[prompt, image_part]
        )
        
        full_text = response.text
        voice_text = full_text.split("Voice Summary:")[-1].strip() if "Voice Summary:" in full_text else "Report ready."
        
        # Save Audio
        os.makedirs("assets", exist_ok=True)
        audio_path = "assets/advice.mp3"
        gTTS(text=voice_text, lang='en').save(audio_path)
        
        return full_text, audio_path