def rechercher_contact(contacts):
    nom_recherche = input("Nom à rechercher: ")

    for contact in contacts:
        if contact["nom"].lower() == nom_recherche.lower():
            print("Contact trouvé:")
            print("Nom:", contact["nom"])
            print("Téléphone:", contact["telephone"])
            print("Email:", contact["email"])
            return

    print("Contact introuvable.")
