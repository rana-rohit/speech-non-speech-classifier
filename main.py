import subprocess
import sys
import os
import re

from config import (
    BASE_DIR, TRANSCRIPTION_FILE, NONSPEECH_REPORT_FILE,
    REPORT_DIR, FINAL_REPORT_FILE, ensure_dirs
)


def run_script(script_name):
    """Run a Python script as a subprocess."""
    if script_name.endswith(".py"):
        module_name = "src." + script_name[:-3]
    else:
        module_name = "src." + script_name

    print(f"\n>>> Running: {module_name}")
    result = subprocess.run([sys.executable, "-m", module_name])

    if result.returncode != 0:
        print(f"Failed: {script_name}")
        sys.exit(1)


def extract_speech():
    """Extract and clean speech transcription text."""
    if not os.path.isfile(TRANSCRIPTION_FILE):
        return "Speech transcription not found."

    with open(TRANSCRIPTION_FILE, "r", encoding="utf-8") as f:
        text = f.read().strip()

    return re.sub(r"\s+", " ", text)


def extract_nonspeech():
    """Extract and clean non-speech sound classifications."""
    if not os.path.isfile(NONSPEECH_REPORT_FILE):
        return "Non-speech report not found."

    clean_lines = []
    with open(NONSPEECH_REPORT_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("NON-SPEECH") and not line.startswith("="):
                if ":" in line:
                    clean_lines.append(line)

    return "\n".join(clean_lines) if clean_lines else "No non-speech sounds detected."


def create_final_report():
    """Generate the final consolidated analysis report."""
    print("\n>>> Generating final report")
    ensure_dirs()

    speech_text = extract_speech()
    nonspeech_text = extract_nonspeech()

    final_content = f"""AUDIO ANALYSIS REPORT
=====================

SPEECH TRANSCRIPTION
--------------------
{speech_text}

DETECTED NON-SPEECH SOUNDS
--------------------------
{nonspeech_text}
"""

    with open(FINAL_REPORT_FILE, "w", encoding="utf-8") as f:
        f.write(final_content)

    print(final_content)
    print(f"Report saved: {FINAL_REPORT_FILE}")


if __name__ == "__main__":
    run_script("separator.py")
    run_script("speech_analyser.py")
    run_script("non_speech_analyser.py")
    create_final_report()
    print("\nPipeline complete!")
