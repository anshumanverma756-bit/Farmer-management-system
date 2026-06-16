
import json

def load_data():
    try:
        with open('details.txt', 'r') as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {
            "farmers": [],
            "crops": [],
            "irrigation": [],
            "land": [],
            "fertilizer_and_pesticide": [],
            "harvests": [],
            "sales": [],
            "report": []
        }

def save_data(farmers, crops, irrigation, land,
              fertilizer_and_pesticide, harvests,
              sales, report):
    data = {
        "farmers": farmers,
        "crops": crops,
        "irrigation": irrigation,
        "land": land,
        "fertilizer_and_pesticide": fertilizer_and_pesticide,
        "harvests": harvests,
        "sales": sales,
        "report": report
    }
    with open('details.txt', 'w') as file:
        json.dump(data, file, indent=4)
    print("Data saved successfully!")
