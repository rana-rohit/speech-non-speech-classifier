"""Test script for Whisper transcription."""

import whisper
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import VOCALS_FILE


def test_transcription():
    """Test Hindi transcription with Whisper large-v3."""
    print("Loading Whisper large-v3 model...")
    model = whisper.load_model("large-v3")

    result = model.transcribe(
        VOCALS_FILE,
        fp16=False,
        language="hi",
        task="transcribe",
        condition_on_previous_text=False,
        temperature=0,
        no_speech_threshold=0.1
    )

    print("Result:", result["text"])
    return result["text"]


if __name__ == "__main__":
    test_transcription()
