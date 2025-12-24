import tensorflow as tf
import tensorflow_hub as hub
import numpy as np
import librosa
import pandas as pd

from config import (
    OTHER_FILE, NONSPEECH_REPORT_FILE, YAMNET_URL,
    TOP_N_SOUNDS, ensure_dirs
)


def classify_non_speech(audio_path=OTHER_FILE):
    """Classify non-speech background sounds using YAMNet."""
    ensure_dirs()

    print("Loading YAMNet model...")
    yamnet = hub.load(YAMNET_URL)

    class_map_path = tf.keras.utils.get_file(
        'yamnet_class_map.csv',
        'https://raw.githubusercontent.com/tensorflow/models/master/research/audioset/yamnet/yamnet_class_map.csv'
    )
    class_names = pd.read_csv(class_map_path)['display_name'].tolist()

    print(f"Loading audio: {audio_path}")
    waveform, sr = librosa.load(audio_path, sr=16000)

    scores, embeddings, spectrogram = yamnet(waveform)
    scores = scores.numpy()
    avg_scores = np.mean(scores, axis=0)

    speech_terms = ["Speech", "Conversation", "Narration", "Babbling"]
    background_sounds = []

    for i in np.argsort(avg_scores)[::-1]:
        if len(background_sounds) >= TOP_N_SOUNDS:
            break
        label = class_names[i]
        score = avg_scores[i]
        if not any(s in label for s in speech_terms):
            background_sounds.append((label, score))

    report_text = "NON-SPEECH BACKGROUND SOUND REPORT\n"
    report_text += "=" * 35 + "\n\n"
    for label, score in background_sounds:
        report_text += f"{label}: {score:.3f}\n"

    with open(NONSPEECH_REPORT_FILE, "w") as f:
        f.write(report_text)

    print(f"\nReport saved: {NONSPEECH_REPORT_FILE}")
    return background_sounds


if __name__ == "__main__":
    results = classify_non_speech()
    print("\nDetected sounds:")
    for label, score in results:
        print(f"  {label}: {score:.3f}")
