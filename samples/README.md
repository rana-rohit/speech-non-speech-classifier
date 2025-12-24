# Sample Audio Files

This directory contains sample audio files for testing the Speech & Non-Speech Audio Recognizer.

## Available Samples
- `1.wav` through `7.wav` - Various audio samples with speech and background sounds

## Usage
To process a sample file, update the `INPUT_AUDIO` path in `config.py`:

```python
INPUT_AUDIO = os.path.join(BASE_DIR, "samples", "1.wav")
```

Then run:
```bash
python main.py
```

## Add Your Own Files
Place your WAV files here and update the config to use them.
