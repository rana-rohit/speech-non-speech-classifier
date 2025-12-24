import os
import torchaudio
import torch
from demucs.pretrained import get_model
from demucs import apply
import noisereduce as nr
import numpy as np

from config import (
    INPUT_AUDIO, SEPARATED_DIR, DEMUCS_MODEL,
    NOISE_REDUCTION_STRENGTH, ensure_dirs
)


def denoise_vocals(vocal_path):
    """Apply noise reduction to the vocal track."""
    print("\n=== Removing noise from vocals ===")
    audio, sr = torchaudio.load(vocal_path)
    audio_np = audio.squeeze().numpy()

    reduced = nr.reduce_noise(
        y=audio_np,
        sr=sr,
        prop_decrease=NOISE_REDUCTION_STRENGTH,
        stationary=False
    )

    if reduced.ndim == 1:
        out_tensor = torch.from_numpy(reduced).unsqueeze(0)
    else:
        out_tensor = torch.from_numpy(reduced)

    out_tensor = out_tensor.float()
    torchaudio.save(vocal_path, out_tensor, sr)
    print(f"Noise removed: {vocal_path}")


def separate_audio(input_audio=INPUT_AUDIO, output_dir=SEPARATED_DIR):
    """Separate audio into vocals and other components using Demucs."""
    if not os.path.isfile(input_audio):
        raise FileNotFoundError(f"Audio file not found: {input_audio}")

    ensure_dirs()

    print(f"Loading Demucs model: {DEMUCS_MODEL}")
    model = get_model(DEMUCS_MODEL)
    model.cpu()
    model.eval()

    print("Loading audio...")
    wav, sr = torchaudio.load(input_audio)

    if wav.ndim == 1:
        wav = wav.unsqueeze(0)
    wav = wav.unsqueeze(0)

    print("\n=== Source Separation ===")
    with torch.no_grad():
        sources = apply.apply_model(model, wav, device="cpu")[0]

    source_names = model.sources
    print("Sources:", source_names)

    saved_files = {}
    for i, name in enumerate(source_names):
        out_path = os.path.join(output_dir, f"{name}.wav")
        audio_to_save = sources[i]
        torchaudio.save(out_path, audio_to_save, sr)
        print(f"Saved: {out_path}")
        saved_files[name] = out_path

    if "vocals" in saved_files:
        denoise_vocals(saved_files["vocals"])

    print("\nSeparation complete!")


if __name__ == "__main__":
    separate_audio()
