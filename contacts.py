contacts = []

def ajouter_contact():
    nom = input("Nom: ")
    telephone = input("Telephone: ")
    email = input("Email: ")

    contact = {
        "nom": nom,
        "telephone": telephone,
        "email": email
    }

    contacts.append(contact)
    print("Contact ajoute avec succes!")
