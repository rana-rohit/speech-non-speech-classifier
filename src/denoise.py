import librosa
import noisereduce as nr
import soundfile as sf
import numpy as np
from scipy.signal import wiener
import os

from config import VOCALS_FILE, SEPARATED_DIR


def denoise_audio(input_file=VOCALS_FILE, output_file=None):
    """Apply spectral gating and Wiener filter for aggressive noise reduction."""
    if output_file is None:
        output_file = os.path.join(SEPARATED_DIR, "vocals_clean.wav")

    print(f"Loading: {input_file}")
    audio, sr = librosa.load(input_file, sr=None)

    print("Applying spectral gating...")
    reduced_noise = nr.reduce_noise(y=audio, sr=sr)

    print("Applying Wiener filter...")
    cleaned = wiener(reduced_noise)
    cleaned = cleaned / np.max(np.abs(cleaned))

    print(f"Saving: {output_file}")
    sf.write(output_file, cleaned, sr)

    return output_file


if __name__ == "__main__":
    output = denoise_audio()
    print(f"Done: {output}")
