import whisper
import os

from config import VOCALS_FILE, TRANSCRIPTION_FILE, WHISPER_MODEL, ensure_dirs

# Models loaded lazily on first use
_lang_model = None
_main_model = None


def _get_models():
    """Load Whisper models (cached after first call)."""
    global _lang_model, _main_model
    if _lang_model is None:
        print("Loading Whisper models...")
        _lang_model = whisper.load_model("base")
        _main_model = whisper.load_model(WHISPER_MODEL)
    return _lang_model, _main_model


def transcribe_audio(path=VOCALS_FILE):
    """Transcribe audio file with automatic language detection."""
    ensure_dirs()
    lang_model, main_model = _get_models()

    # Detect language
    detect = lang_model.transcribe(path)
    detected_lang = detect["language"]
    print(f"Detected language: {detected_lang}")

    # Transcribe with appropriate language
    if detected_lang in ["hi", "ur", "hr"]:
        print("Transcribing as Hindi...")
        result = main_model.transcribe(path, language="hi")
    elif detected_lang == "en":
        print("Transcribing as English...")
        result = main_model.transcribe(path, language="en")
    else:
        print(f"Using auto-detect for '{detected_lang}'...")
        result = main_model.transcribe(path)

    text_output = result["text"]
    save_speech_text(text_output)
    return text_output


def save_speech_text(text):
    """Save transcribed text to file."""
    with open(TRANSCRIPTION_FILE, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Transcription saved: {TRANSCRIPTION_FILE}")


if __name__ == "__main__":
    final_text = transcribe_audio()
    print("\nTranscription:\n", final_text)
