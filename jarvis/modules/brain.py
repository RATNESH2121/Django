import google.generativeai as genai
import config
import os
from PIL import Image
import io
import cv2

class Brain:
    def __init__(self):
        if not config.GEMINI_API_KEY or config.GEMINI_API_KEY == "YOUR_API_KEY_HERE":
            print("WARNING: Gemini API Key not found in config.py.")
            self.model = None
            self.error_msg = "Please set your Gemini API key in config.py."
        else:
            genai.configure(api_key=config.GEMINI_API_KEY)
            try:
                # Dynamically pick the best available model
                available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
                print(f"Brain: Available models: {available_models}")
                
                # Preferred order
                preferred = [
                    'models/gemini-2.0-flash', 
                    'models/gemini-1.5-flash', 
                    'models/gemini-2.0-flash-lite',
                    'models/gemini-1.5-pro', 
                    'models/gemini-pro'
                ]
                model_name = None
                for p in preferred:
                    if p in available_models:
                        model_name = p
                        break
                
                if not model_name and available_models:
                    model_name = available_models[0]
                
                if model_name:
                    print(f"Brain: Initializing with {model_name}")
                    self.model = genai.GenerativeModel(model_name)
                    self.chat = self.model.start_chat(history=[])
                    self.error_msg = None
                    # System setup - wrap in try-except so a quota error here doesn't disable the brain
                    try:
                        self.chat.send_message("You are Jarvis, the advanced AI assistant from Iron Man. Address the user as 'Sir'. Keep responses concise.")
                    except Exception as e:
                        print(f"Brain: System prompt failed (likely quota), continuing anyway: {e}")
                else:
                    print("No suitable Gemini model found.")
                    self.model = None
                    self.error_msg = "No suitable Gemini model found for this API key."
            except Exception as e:
                print(f"Error initializing Brain: {e}")
                self.model = None
                self.error_msg = f"API Error: {e}"

    def think(self, user_text, image_frame=None):
        """Processes user text and optionally an image, returns an AI response."""
        if not self.model:
            return self.error_msg or "Brain not initialized."
        
        try:
            if image_frame is not None:
                # Convert OpenCV BGR to RGB
                rgb_frame = cv2.cvtColor(image_frame, cv2.COLOR_BGR2RGB)
                pil_img = Image.fromarray(rgb_frame)
                
                # Send both text and image
                response = self.model.generate_content([user_text, pil_img])
                return response.text.replace("*", "").strip()
            else:
                response = self.chat.send_message(user_text)
                return response.text.replace("*", "").strip()
        except Exception as e:
            if "429" in str(e) or "quota" in str(e).lower():
                return "I've reached my thinking limit (Quota Exceeded). SIR, please wait a moment or check your API limit."
            return f"I'm having trouble connecting to my brain. {e}"

if __name__ == "__main__":
    brain = Brain()
    # Mocking a configured key for test if needed, or it will print warning
    print(brain.think("Hello, who are you?"))
