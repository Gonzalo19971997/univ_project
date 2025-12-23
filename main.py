from utils import read_json, write_json, find_by_id, delete_by_id
from auth import login, create_admin

STUDENTS_FILE = "students.json"
PROFESSORS_FILE = "professors.json"
PAYMENTS_FILE = "payments.json"

# ---------------- Menu principal ---------------- #
def main_menu():
    print("\n=== Menu Principal ===")
    print("1. Gestion des étudiants")
    print("2. Gestion des professeurs")
    print("3. Gestion des paiements")
    print("4. Gestion des comptes admin")
    print("5. Quitter")
    return input("Choix : ")

# ---------------- Étudiants ---------------- #
def students_menu():
    students = read_json(STUDENTS_FILE)
    while True:
        print("\n--- Gestion des étudiants ---")
        print("1. Ajouter un étudiant")
        print("2. Voir tous les étudiants")
        print("3. Rechercher un étudiant")
        print("4. Modifier un étudiant")
        print("5. Supprimer un étudiant")
        print("6. Retour")
        choice = input("Choix : ")

        if choice == "1":
            name = input("Nom : ")
            student_id = len(students) + 1
            students.append({"id": student_id, "name": name})
            write_json(STUDENTS_FILE, students)
            print("Étudiant ajouté !")

        elif choice == "2":
            if students:
                for s in students:
                    print(f"{s['id']} - {s['name']}")
            else:
                print("Aucun étudiant trouvé.")

        elif choice == "3":
            sid = int(input("ID de l'étudiant : "))
            student = find_by_id(students, sid)
            if student:
                print(f"{student['id']} - {student['name']}")
            else:
                print("Étudiant non trouvé.")

        elif choice == "4":
            sid = int(input("ID de l'étudiant à modifier : "))
            student = find_by_id(students, sid)
            if student:
                new_name = input("Nouveau nom : ")
                student["name"] = new_name
                write_json(STUDENTS_FILE, students)
                print("Étudiant modifié !")
            else:
                print("Étudiant non trouvé.")

        elif choice == "5":
            sid = int(input("ID de l'étudiant à supprimer : "))
            if delete_by_id(students, sid):
                write_json(STUDENTS_FILE, students)
                print("Étudiant supprimé !")
            else:
                print("Étudiant non trouvé.")

        elif choice == "6":
            break
        else:
            print("Choix invalide !")

# ---------------- Professeurs ---------------- #
def professors_menu():
    professors = read_json(PROFESSORS_FILE)
    while True:
        print("\n--- Gestion des professeurs ---")
        print("1. Ajouter un professeur")
        print("2. Voir tous les professeurs")
        print("3. Rechercher un professeur")
        print("4. Modifier un professeur")
        print("5. Supprimer un professeur")
        print("6. Retour")
        choice = input("Choix : ")

        if choice == "1":
            name = input("Nom : ")
            pid = len(professors) + 1
            professors.append({"id": pid, "name": name})
            write_json(PROFESSORS_FILE, professors)
            print("Professeur ajouté !")

        elif choice == "2":
            if professors:
                for p in professors:
                    print(f"{p['id']} - {p['name']}")
            else:
                print("Aucun professeur trouvé.")

        elif choice == "3":
            pid = int(input("ID du professeur : "))
            prof = find_by_id(professors, pid)
            if prof:
                print(f"{prof['id']} - {prof['name']}")
            else:
                print("Professeur non trouvé.")

        elif choice == "4":
            pid = int(input("ID du professeur à modifier : "))
            prof = find_by_id(professors, pid)
            if prof:
                new_name = input("Nouveau nom : ")
                prof["name"] = new_name
                write_json(PROFESSORS_FILE, professors)
                print("Professeur modifié !")
            else:
                print("Professeur non trouvé.")

        elif choice == "5":
            pid = int(input("ID du professeur à supprimer : "))
            if delete_by_id(professors, pid):
                write_json(PROFESSORS_FILE, professors)
                print("Professeur supprimé !")
            else:
                print("Professeur non trouvé.")

        elif choice == "6":
            break
        else:
            print("Choix invalide !")

# ---------------- Paiements ---------------- #
def payments_menu():
    payments = read_json(PAYMENTS_FILE)
    students = read_json(STUDENTS_FILE)
    while True:
        print("\n--- Gestion des paiements ---")
        print("1. Ajouter un paiement")
        print("2. Voir tous les paiements")
        print("3. Vérifier les paiements d'un étudiant")
        print("4. Supprimer un paiement")
        print("5. Retour")
        choice = input("Choix : ")

        if choice == "1":
            if not students:
                print("Aucun étudiant trouvé.")
                continue
            sid = int(input("ID de l'étudiant : "))
            student = find_by_id(students, sid)
            if not student:
                print("Étudiant non trouvé.")
                continue
            amount = float(input("Montant : "))
            payments.append({"student_id": sid, "amount": amount})
            write_json(PAYMENTS_FILE, payments)
            print("Paiement ajouté !")

        elif choice == "2":
            if payments:
                for p in payments:
                    print(f"Étudiant ID {p['student_id']} - Montant : {p['amount']}")
            else:
                print("Aucun paiement trouvé.")

        elif choice == "3":
            sid = int(input("ID de l'étudiant : "))
            student_payments = [p for p in payments if p["student_id"] == sid]
            if student_payments:
                total = sum(p["amount"] for p in student_payments)
                print(f"Total payé : {total}")
                for p in student_payments:
                    print(f"- Montant : {p['amount']}")
            else:
                print("Aucun paiement trouvé pour cet étudiant.")

        elif choice == "4":
            sid = int(input("ID du paiement à supprimer : "))
            if delete_by_id(payments, sid):
                write_json(PAYMENTS_FILE, payments)
                print("Paiement supprimé !")
            else:
                print("Paiement non trouvé.")

        elif choice == "5":
            break
        else:
            print("Choix invalide !")

# ---------------- Admin ---------------- #
def admin_menu():
    while True:
        print("\n--- Gestion des comptes admin ---")
        print("1. Créer un admin")
        print("2. Retour")
        choice = input("Choix : ")

        if choice == "1":
            create_admin()
        elif choice == "2":
            break
        else:
            print("Choix invalide !")

# ---------------- Programme principal ---------------- #
def main():
    print("=== Bienvenue dans le mini-ERP universitaire ===")
    if not login():
        return

    while True:
        choice = main_menu()
        if choice == "1":
            students_menu()
        elif choice == "2":
            professors_menu()
        elif choice == "3":
            payments_menu()
        elif choice == "4":
            admin_menu()
        elif choice == "5":
            print("Au revoir !")
            break
        else:
            print("Choix invalide !")

if __name__ == "__main__":
    main()
