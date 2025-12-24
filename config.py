"""Centralized configuration for Speech & Non-Speech Audio Recognizer."""

import os

# Base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Input audio file
INPUT_AUDIO = os.path.join(BASE_DIR, "samples", "1.wav")

# Output directories
OUTPUT_BASE = os.path.join(BASE_DIR, "output")
SEPARATED_DIR = os.path.join(OUTPUT_BASE, "separated")
TRANSCRIPTION_DIR = os.path.join(OUTPUT_BASE, "transcriptions")
REPORT_DIR = os.path.join(OUTPUT_BASE, "reports")

# Output files
VOCALS_FILE = os.path.join(SEPARATED_DIR, "vocals.wav")
OTHER_FILE = os.path.join(SEPARATED_DIR, "other.wav")
TRANSCRIPTION_FILE = os.path.join(TRANSCRIPTION_DIR, "transcription.txt")
NONSPEECH_REPORT_FILE = os.path.join(TRANSCRIPTION_DIR, "nonspeech_report.txt")
FINAL_REPORT_FILE = os.path.join(REPORT_DIR, "final_report.txt")

# Model settings
DEMUCS_MODEL = "htdemucs"
WHISPER_MODEL = "large"
YAMNET_URL = "https://tfhub.dev/google/yamnet/1"

# Processing settings
TOP_N_SOUNDS = 10
NOISE_REDUCTION_STRENGTH = 0.9


def ensure_dirs():
    """Create output directories if they don't exist."""
    os.makedirs(SEPARATED_DIR, exist_ok=True)
    os.makedirs(TRANSCRIPTION_DIR, exist_ok=True)
    os.makedirs(REPORT_DIR, exist_ok=True)
