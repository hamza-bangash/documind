import json

def load_data(file_path):
    try:
         with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data
    except FileNotFoundError:
        print("File not found")
    except Exception as e:
        print(f"Error : {e}")
    return None

