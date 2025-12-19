import json
from datetime import datetime

def save_transcription(result, json_path):
    data = {
        "language": result.get("language"),
        "text": result.get("text"),
        "segments": result.get("segments"),
        "created_at": datetime.utcnow().isoformat()
    }

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("📄 JSON saved:", json_path)