import random
from database import collection_persos, collection_equipes, collection_monstres

def afficher_header(texte: str):
    # Affiche le header
    print("-" * 50)
    print(texte.center(50))
    print("-" * 50)

def afficher_menu():
    # Efface le terminal
    print("\033c", end="", flush=True)
    titre="jeux de combat"
    afficher_header(titre)
    # Affiche option menu
    print("1. Lancer le jeux")
    print("2. Voir le top 3")
    print("3. Quitter")

def verif_nombre(nb, min, max):
    # verifie que l'entre est un nb entier
    try:
        nb = int(nb)
        #verifie si le nb est entre le min et max
        if min <= nb <= max:
            return True
        else:
            return False
    except ValueError:
        # Si sa ne fonctione pas return False
        return False

def choix_menu():
    # demander al'utilisateur sons choix
    choix = input("Entrez votre choix : ")
    # rediriger vers le choix du joueur
    if choix == "1":
        print("Lancement du jeux...")
        creer_equipe()
    elif choix == "2":
        print("Top 3 a venir...")
        return("top3")
    elif choix == "3":
        print("Au revoir !")
        quit
    else:
        # si le choix est mauvais msg + retour au debut
        print("Choix invalide")
        choix_menu()

def afficher_persos(persos_disponibles):
    # affichage des perso
    print("--- Personnages disponibles ---")
    for p in persos_disponibles:
        print(f"{p['id']}. {p['nom']} | ATK: {p['ATK']} | DEF: {p['DEF']} | PV: {p['PV']}")

def choisir_perso(persos_disponibles, numero):
    # Affiche les personnages disponibles et demande un choix
    afficher_persos(persos_disponibles)
    print(f"Choisissez le personnage n°{numero} :")
    choix = input("Votre choix : ")

    # Vérifie que le choix est un nombre valide entre 1 et 10
    if not verif_nombre(choix, 1, 10):
        print("Entrer un nombre valide")
        return None

    # Recherche le personnage correspondant à l'id choisi
    choix = int(choix)
    for p in persos_disponibles:
        if p["id"] == choix:
            return p

    # Aucun personnage trouvé avec cet id
    print("Personnage invalide, réessaie !")
    return None

def sauvegarder_equipe(nom_equipe, equipe):
    # Insère l'équipe dans la base de données
    collection_equipes.insert_one({
        "nom_equipe": nom_equipe,
        "personnages": equipe
    })
    # Confirme la sauvegarde
    print(f"Équipe '{nom_equipe}' sauvegardée !")

def afficher_equipe(equipe):
    # Affiche le récapitulatif de l'équipe finale
    print("Votre équipe finale :")
    for p in equipe:
        print(f"  → {p['nom']} | ATK: {p['ATK']} | DEF: {p['DEF']} | PV: {p['PV']}")

def creer_equipe():
    # Récupère tous les personnages disponibles depuis la base de données
    persos_disponibles = list(collection_persos.find({}))
    equipe = []
    # Demande le nom de l'équipe au joueur
    nom_equipe = input("Entrez le nom de votre équipe : ")

    # Boucle jusqu'à ce que 3 personnages soient choisis
    i = 0
    while i < 3:
        # Efface le terminal et demande le prochain personnage
        print("\033c", end="", flush=True)
        perso = choisir_perso(persos_disponibles, i + 1)
        if perso:
            # Ajoute le personnage à l'équipe et le retire des disponibles
            equipe.append(perso)
            persos_disponibles.remove(perso)
            i += 1
            print("\033c", end="", flush=True)
            print(f"{perso['nom']} ajouté à l'équipe !")
    afficher_equipe(equipe)
    # Sauvegarde l'équipe dans la base de données
    sauvegarder_equipe(nom_equipe, equipe)
    return equipe

def monstre_random():
    #choisir un monstre random de la liste
    monstres = list(collection_monstres.find({}))
    monstre = random.choice(monstres).copy()
    #dire que le monstre aparait avec ces stats
    print(f"Un {monstre['nom']} apparaît !")
    print(f"ATK: {monstre['ATK']} | DEF: {monstre['DEF']} | PV: {monstre['PV']}")
    return monstre

def ATK(equip, monstre):
    #msg + verif perso en vie + calcul des dégats
    print("votre equipe attaque !!!")
    for perso in equip:
        if perso["PV"] > 0:
            degats = (perso["ATK"] - monstre["DEF"])
            monstre["PV"] -= degats
            print(f"{perso['nom']} inflige {degats} dégâts → {monstre['nom']} PV: {max(0, monstre['PV'])}")


def main():
    # Affiche le menu principal
    afficher_menu()
    # Gère le choix du joueur
    choix_menu()


# Point d'entrée du programme
main()