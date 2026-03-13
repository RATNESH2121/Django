import pyttsx3
import config

class VoiceOutput:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.set_voice()

    def set_voice(self):
        try:
            voices = self.engine.getProperty('voices')
            # Try to find a female voice (usually at index 1 on Windows)
            # If not found, default to the first available voice
            if len(voices) > 1:
                self.engine.setProperty('voice', voices[1].id)  # 'Zira' usually
            else:
                self.engine.setProperty('voice', voices[0].id)
            
            self.engine.setProperty('rate', config.VOICE_RATE)
            self.engine.setProperty('volume', config.VOICE_VOLUME)
        except Exception as e:
            print(f"Error setting voice: {e}")

    def speak(self, text):
        """Speaks the given text."""
        print(f"Jarvis: {text}")
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except RuntimeError:
             # Handle cases where the loop is already running
             pass

if __name__ == "__main__":
    # Test
    speaker = VoiceOutput()
    speaker.speak("Hello sir, I am ready.")
