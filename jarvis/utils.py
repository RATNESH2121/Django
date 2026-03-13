def clean_text(text):
    """Cleans text for TTS processing."""
    if not text:
        return ""
    return text.replace("*", "").strip()
