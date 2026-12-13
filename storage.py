import json

def save_result(data):
    history = load_result()

    if isinstance(history, dict):
        history = [history]

    history.append(data)

    with open("history.json", "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4, ensure_ascii=False)


def load_result():
    try:
        with open("history.json", "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return []