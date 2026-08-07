import sys
import json
from pathlib import Path
from datetime import datetime

from dashboard import add_log


#
# Determine application folder
#

if getattr(sys, "frozen", False):
    # Running as a PyInstaller EXE
    BASE_DIR = Path(sys.executable).parent
else:
    # Running normally from Python
    BASE_DIR = Path(__file__).parent


#
# Log folder
#

LOG_FOLDER = BASE_DIR / "logs"
LOG_FOLDER.mkdir(parents=True, exist_ok=True)


#
# Logger
#

def log(message, level="INFO"):

    entry = {
        "timestamp": datetime.now().strftime("%H:%M:%S"),
        "level": level,
        "message": message
    }

    # Save to JSONL
    logfile = LOG_FOLDER / (
        datetime.now().strftime("%Y-%m-%d") + ".jsonl"
    )

    with open(logfile, "a", encoding="utf-8") as f:
        f.write(
            json.dumps(
                entry,
                ensure_ascii=False
            ) + "\n"
        )

    # Send to Rich dashboard
    add_log(entry)