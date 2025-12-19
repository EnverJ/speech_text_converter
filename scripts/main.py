from scripts.record_audio import record_audio
from scripts.transcribe import transcribe_audio
from scripts.save_json import save_transcription
import time
import os

audio_file = "../audio/recordings/uyghur_input.wav"
json_file = "../output/transcripts/uyghur_output.json"

os.makedirs("../audio/recordings", exist_ok=True)
os.makedirs("../output/transcripts", exist_ok=True)

record_audio(audio_file, duration=6)

result = transcribe_audio(audio_file)

save_transcription(result, json_file)