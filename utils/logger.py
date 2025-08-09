import os
import json
from datetime import datetime
from rich.console import Console
from rich.markup import escape

console = Console()
LOG_FILE = "data/logs.json"

def log_event(reason):
    event = {
        "timestamp": datetime.now().isoformat(),
        "reason": reason
    }

    # Save to file
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r+", encoding="utf-8") as f:
            data = json.load(f)
            data.append(event)
            f.seek(0)
            json.dump(data, f, indent=4)
    else:
        with open(LOG_FILE, "w", encoding="utf-8") as f:
            json.dump([event], f, indent=4)

    console.log(f"[bold yellow]Suspicious:[/] [red]{escape(reason)}[/] at [green]{event['timestamp']}[/]")