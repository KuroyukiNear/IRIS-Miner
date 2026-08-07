import json
from pathlib import Path
from datetime import datetime

from dashboard import add_log

LOG_FOLDER = Path(__file__).parent / "logs"
LOG_FOLDER.mkdir(exist_ok=True)


def log(message, level="INFO"): # Level defaults to INFO if not specified.

    entry = {
        "timestamp": datetime.now().strftime("%H:%M:%S"),
        "level": level,
        "message": message,
    }

    logfile = LOG_FOLDER / (datetime.now().strftime("%Y-%m-%d") + ".jsonl")

    with open(logfile, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    add_log(entry)