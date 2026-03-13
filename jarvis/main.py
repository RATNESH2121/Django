import threading
import time
import config
from modules.voice_input import VoiceInput
from modules.voice_output import VoiceOutput
from modules.brain import Brain
from modules.automation import Automation
# Optional: Import Vision only if enabled to avoid camera startup on import
if config.ENABLE_VISION:
    from modules.vision import Vision

# Global vision object to share between threads
vision_system = None

def run_vision():
    global vision_system
    if config.ENABLE_VISION:
        try:
            vision_system = Vision()
            vision_system.run()
        except Exception as e:
            print(f"Vision error: {e}")

def main():
    print("Initializing Jarvis...")
    global vision_system
    
    # Initialize Modules
    ear = VoiceInput()
    mouth = VoiceOutput()
    brain = Brain()
    automation = Automation()
    
    # Start Vision in separate thread
    if config.ENABLE_VISION:
        vision_thread = threading.Thread(target=run_vision)
        vision_thread.daemon = True
        vision_thread.start()
        mouth.speak("Vision system online.")
        time.sleep(1) # Give camera time to warm up

    mouth.speak("I am back online, sir. Systems are fully operational.")

    while True:
        # Input Handling
        if config.INPUT_MODE == 'text':
            try:
                user_text = input("You: ")
            except EOFError:
                break
        else:
            user_text = ear.listen()
        
        if user_text:
            user_text = user_text.lower()
            
            # Special command: Exit
            if any(word in user_text for word in ["stop", "exit", "goodbye", "terminate"]):
                mouth.speak("Shutting down systems. Goodbye, sir.")
                break
            
            # Automation Commands
            if "open" in user_text:
                status = automation.execute_command(user_text)
                if status:
                    mouth.speak(status)
                    continue # Skip brain if it's a direct command

            # Vision integration: "What do you see" or "Look at this"
            image = None
            if any(word in user_text for word in ["see", "look", "what is this", "describe"]):
                if vision_system:
                    mouth.speak("Analyzing visual input...")
                    image = vision_system.get_snapshot()
                    if image is None:
                        mouth.speak("I can't see anything right now.")
                else:
                    mouth.speak("My vision system is not enabled, sir.")

            # Send to Brain
            if "open" not in user_text: # Don't send simple open commands to brain
                response = brain.think(user_text, image_frame=image)
                mouth.speak(response)

if __name__ == "__main__":
    main()

