import os

# Google Gemini API Key
# USER ACTION REQUIED: Replace with your actual key from Google AI Studio
GEMINI_API_KEY = "AIzaSyDErNwzMlQ09Ntvm9Mo1qvMk9fsW50olPw"

# Logic Flags
ENABLE_VISION = True # Enabled for testing
INPUT_MODE = 'voice' # Options: 'voice', 'text'


# Voice Settings
VOICE_RATE = 160  # Slower than default (200) for a softer tone
VOICE_VOLUME = 1.0

# Vision Settings
HAND_DETECTION_CONFIDENCE = 0.7
HAND_TRACKING_CONFIDENCE = 0.7
MOUSE_SENSITIVITY = 1.5
CLICK_THRESHOLD = 0.04 # Distance between fingers to trigger click
