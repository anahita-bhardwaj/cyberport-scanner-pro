import json


def save_txt(data):
    with open("results.txt", "w") as f:
        for item in data:
            f.write(str(item) + "\n")


def save_json(data):
    with open("results.json", "w") as f:
        json.dump(data, f, indent=4)