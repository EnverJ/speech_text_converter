import whisper

model = whisper.load_model("medium")  # medium or large works best for Uyghur

def transcribe_audio(audio_path):
    result = model.transcribe(
        audio_path,
        language="uz",   # Force Uzbek
        task="transcribe",
        fp16=False,          # Disable fp16 for compatibility
    )
    print("Detected language:", result.get("language"))
    return result