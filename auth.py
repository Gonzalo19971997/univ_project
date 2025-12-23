from utils import read_json, write_json

USERS_FILE = "users.json"

def login():
    """Connexion admin."""
    username = input("Nom d'utilisateur : ")
    password = input("Mot de passe : ")
    users = read_json(USERS_FILE)
    
    for user in users:
        if user["username"] == username and user["password"] == password:
            print("\nConnexion réussie !")
            return True
    print("\nNom d'utilisateur ou mot de passe incorrect.")
    return False

def create_admin():
    """Créer un nouveau compte admin."""
    username = input("Nouveau nom d'utilisateur : ")
    password = input("Mot de passe : ")
    users = read_json(USERS_FILE)
    
    if any(u["username"] == username for u in users):
        print("Ce nom d'utilisateur existe déjà !")
        return
    
    users.append({"username": username, "password": password})
    write_json(USERS_FILE, users)
    print("Admin créé avec succès !")
