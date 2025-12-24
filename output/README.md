# Output Directory

This directory contains all generated output files from the audio analysis pipeline.

## Structure

```
output/
├── separated/       - Audio source separation outputs (vocals.wav, other.wav, etc.)
├── transcriptions/  - Speech transcription and non-speech classification reports
└── reports/         - Final consolidated analysis reports
```

## Generated Files

### separated/
- `vocals.wav` - Isolated vocal track
- `other.wav` - Background audio (music, noise, etc.)
- `drums.wav`, `bass.wav` - Additional stems (if using Demucs)

### transcriptions/
- `transcription.txt` - Speech-to-text transcription
- `nonspeech_report.txt` - Classified non-speech sounds with confidence scores

### reports/
- `final_report.txt` - Complete unified analysis report

---

**Note:** All files in this directory are automatically generated and can be safely deleted. They will be regenerated when you run the pipeline.
