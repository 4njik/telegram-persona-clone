import datetime
import json
import os
from collections import defaultdict
from pathlib import Path
from tkinter import filedialog
import tkinter as tk


def select_file():
    root = tk.Tk()
    root.withdraw()
    file_path = filedialog.askopenfilename(filetypes=[("JSON files", "*.json")])
    root.destroy()
    return file_path


def parseContext():
    file_path = select_file()
    if not file_path:
        return

    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    groupName = data["name"]

    users = defaultdict(lambda: {'count': 0, 'messages': []})

    for msg in data['messages']:
        name = msg.get('from')
        if not name:
            continue

        users[name]['count'] += 1

        text_data = msg.get('text', '')
        if isinstance(text_data, str):
            text = text_data
        elif isinstance(text_data, list):
            text = ''
            for item in text_data:
                if isinstance(item, str):
                    text += item
                elif isinstance(item, dict) and 'text' in item:
                    text += item['text']
        else:
            text = ''

        if text.strip():
            users[name]['messages'].append(text)

    for name, data in sorted(users.items(), key=lambda x: x[1]['count'], reverse=True):
        print(f"{name} ({data['count']})")

        timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')

        project_root = Path(__file__).parent.parent.parent
        data_dir = project_root / "data" / "contexts" / groupName / timestamp
        data_dir.mkdir(parents=True, exist_ok=True)


        filename = data_dir / f"{name}.txt"

        with open(filename, 'w', encoding='utf-8') as f:
            for msg in data['messages']:
                f.write(msg + '\n')