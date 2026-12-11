import json

def save_result(data):
    with open("history.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def load_result():
    with open("history.json", "r", encoding="utf-8") as file:
        return json.load(file)
