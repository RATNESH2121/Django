import google.generativeai as genai
import config
import sys

def test_gemini():
    print(f"Checking API Key: {config.GEMINI_API_KEY[:5]}...")
    genai.configure(api_key=config.GEMINI_API_KEY)
    
    try:
        print("Fetching available models...")
        available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
        print(f"Models found: {len(available_models)}")
        for m in available_models:
            print(f" - {m}")
        
        if not available_models:
            print("ERROR: No models available for this key.")
            return

        # Pick the first one for testing
        test_model = available_models[0]
        print(f"\nTesting connection with: {test_model}")
        model = genai.GenerativeModel(test_model)
        response = model.generate_content("Say 'Gemini is online!'")
        print(f"Response: {response.text}")
        print("\nSUCCESS: Gemini API is working correctly.")
        
    except Exception as e:
        print(f"\nERROR: {e}")
        if "429" in str(e):
            print("Note: You have exceeded your API quota. Please wait a moment or check your Google AI Studio billing.")

if __name__ == "__main__":
    test_gemini()
