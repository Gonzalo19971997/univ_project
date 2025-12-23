import json

def read_json(file_path):
    """Lit les données JSON depuis un fichier."""
    try:
        with open(file_path, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

def write_json(file_path, data):
    """Écrit des données JSON dans un fichier."""
    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)

def find_by_id(data_list, _id):
    """Recherche un élément par son ID."""
    for item in data_list:
        if item.get("id") == _id:
            return item
    return None

def delete_by_id(data_list, _id):
    """Supprime un élément par son ID."""
    for i, item in enumerate(data_list):
        if item.get("id") == _id:
            del data_list[i]
            return True
    return False
