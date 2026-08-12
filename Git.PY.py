
import time


# ============================================================
# SMART HOME
# Programme en Python - Console
# ============================================================


# ============================================================
# FONCTION : NOM DU MODE
# ============================================================

MODE_NORMAL = 0
MODE_NUIT = 1
MODE_ABSENCE = 2


def obtenirNomMode(mode):
    if mode == MODE_NORMAL:
        return "Normal"

    elif mode == MODE_NUIT:
        return "Nuit"

    elif mode == MODE_ABSENCE:
        return "Absence"

    else:
        return "Inconnu"


# ============================================================
# FONCTION : CONNEXION
# ============================================================

def connexion():
    nomCorrect = "maryam"
    motCorrect = "0000"

    print()
    print("========================================")
    print("              CONNEXION")
    print("========================================")

    nom = input("\nNom d'utilisateur : ")
    motDePasse = input("Mot de passe : ")

    if nom == nomCorrect and motDePasse == motCorrect:
        return nom

    return None


# ============================================================
# FONCTION : AFFICHER L'HEURE
# ============================================================

def afficherHeure():
    maintenant = time.localtime()

    print(
        f"{maintenant.tm_hour:02d}:"
        f"{maintenant.tm_min:02d}:"
        f"{maintenant.tm_sec:02d}",
        end=""
    )


# ============================================================
# FONCTION : AFFICHER L'ETAT DE LA MAISON
# ============================================================

def afficherEtatMaison(
    temperature,
    lampe,
    porte,
    presence,
    alerte,
    alarme,
    mode
):
    print()
    print("========================================")
    print("          ETAT DE LA MAISON")
    print("========================================")

    print(f"Temperature : {temperature:.1f} C")

    print(f"Lampe       : {'ON' if lampe else 'OFF'}")

    print(f"Porte       : {'Ouverte' if porte else 'Fermee'}")

    print(f"Presence    : {'Detectee' if presence else 'Aucune'}")

    print(f"Alerte      : {'Active' if alerte else 'Desactivee'}")

    print(f"Alarme      : {'Active' if alarme else 'Desactivee'}")

    print("Heure       : ", end="")
    afficherHeure()
    print()

    print(f"Mode        : {obtenirNomMode(mode)}")

    print("========================================")


# ============================================================
# FONCTION : GERER LA LAMPE
# ============================================================

def gererLampe(lampe, alarme):
    print()
    print("========================================")
    print("            GESTION DE LA LAMPE")
    print("========================================")

    print(f"Etat actuel : {'ON' if lampe else 'OFF'}")

    if alarme:
        print("\nATTENTION !")
        print("L'alarme est active.")
        print("La lampe est desactivee pour des raisons de securite.")

        return lampe

    print("\nVoulez-vous allumer ou eteindre la lampe ?\n")

    print("1. Allumer")
    print("2. Eteindre")

    choix = int(input("\nVotre choix : "))

    if choix == 1:
        lampe = 1
        print("\nLampe allumee.")

    elif choix == 2:
        lampe = 0
        print("\nLampe eteinte.")

    else:
        print("\nChoix incorrect.")

    return lampe


# ============================================================
# FONCTION : GERER LA PORTE
# ============================================================

def gererPorte(porte, alarme):
    print()
    print("========================================")
    print("            GESTION DE LA PORTE")
    print("========================================")

    print(f"Etat actuel : {'Ouverte' if porte else 'Fermee'}")

    if alarme:
        print("\nATTENTION !")
        print("L'alarme est active.")
        print("La porte est verrouillee.")

        return porte

    print("\nVoulez-vous fermer ou ouvrir la porte ?\n")

    print("1. Fermer")
    print("2. Ouvrir")

    choix = int(input("\nVotre choix : "))

    if choix == 1:
        porte = 0
        print("\nPorte fermee.")

    elif choix == 2:
        porte = 1
        print("\nPorte ouverte.")

    else:
        print("\nChoix incorrect.")

    return porte


# ============================================================
# FONCTION : GERER LA TEMPERATURE
# ============================================================

def gererTemperature(temperature):
    print()
    print("========================================")
    print("       TEMPERATURE DE LA MAISON")
    print("========================================")

    print(f"Temperature actuelle : {temperature:.1f} C")

    nouvelleTemperature = float(
        input(
            "\nEntrez la temperature de maison souhaitee "
            "(10 - 30 C) : "
        )
    )

    while nouvelleTemperature < 10.0 or nouvelleTemperature > 30.0:
        print("\nTemperature incorrecte.")
        print("La temperature doit etre entre 10 et 30 C.")

        nouvelleTemperature = float(
            input(
                "\nEntrez la temperature de maison souhaitee "
                "(10 - 30 C) : "
            )
        )

    temperature = nouvelleTemperature

    print(f"\nTemperature modifiee : {temperature:.1f} C")

    return temperature


# ============================================================
# FONCTION : GERER LA PRESENCE / MOUVEMENT
# ============================================================

def gererPresence(presence):
    print()
    print("========================================")
    print("       PRESENCE / MOUVEMENT")
    print("========================================")

    print(
        "\nY a-t-il une presence ou un mouvement "
        "dans la maison ?\n"
    )

    print("1. Oui")
    print("2. Non")

    choix = int(input("\nVotre choix : "))

    if choix == 1:
        presence = 1

        print("\nPresence / mouvement detecte.")

    elif choix == 2:
        presence = 0

        print("\nAucune presence / mouvement detecte.")

    else:
        print("\nChoix incorrect.")

    return presence


# ============================================================
# FONCTION : DETECTION D'INTRUSION
# ============================================================

def detecterIntrusion(mode, presence, porte):
    print()
    print("========================================")
    print("          DETECTION D'INTRUSION")
    print("========================================")

    print("\nVerification des conditions...\n")

    print(f"Mode : {obtenirNomMode(mode)}")

    print(
        f"Presence / mouvement : "
        f"{'Detecte' if presence else 'Aucun'}"
    )

    print(f"Porte : {'Ouverte' if porte else 'Fermee'}")

    if mode != MODE_ABSENCE:
        print("\nLe mode Absence n'est pas active.")
        print("Aucune intrusion detectee.")

        return 0

    if not presence:
        print("\nAucun mouvement detecte.")
        print("Aucune intrusion detectee.")

        return 0

    if not porte:
        print("\nLa porte est fermee.")
        print("Aucune intrusion detectee.")

        return 0

    print()
    print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
    print("          INTRUSION DETECTEE !")
    print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")

    return 1


# ============================================================
# FONCTION : ACTIVER L'ALARME
# ============================================================

def activerAlarme(alarme, alerte, porte, lampe):
    alarme = 1
    alerte = 1

    porte = 0
    lampe = 0

    print()
    print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
    print("        ALERTE : INTRUSION DETECTEE")
    print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")

    print("\nAlerte : ACTIVE")
    print("Alarme : ACTIVE")
    print("Porte  : Fermee")
    print("Lampe  : OFF")

    return alarme, alerte, porte, lampe


# ============================================================
# FONCTION : DESACTIVER L'ALARME
# ============================================================

def desactiverAlarme(alarme, alerte):
    alarme = 0
    alerte = 0

    print()
    print("========================================")
    print("          ALARME DESACTIVEE")
    print("========================================")

    print("Alerte : Desactivee")
    print("Alarme : Desactivee")

    return alarme, alerte


# ============================================================
# FONCTION : GERER L'ALARME
# ============================================================

def gererAlarme(
    alarme,
    alerte,
    porte,
    lampe,
    mode,
    presence
):
    print()
    print("========================================")
    print("               ALARME")
    print("========================================")

    print(
        f"Etat actuel : "
        f"{'ACTIVE' if alarme else 'DESACTIVEE'}"
    )

    if not alarme:
        print(
            "\nVoulez-vous verifier les conditions "
            "d'intrusion ?\n"
        )

        print("1. Oui")
        print("2. Non")

        choix = int(input("\nVotre choix : "))

        if choix == 1:

            if detecterIntrusion(
                mode,
                presence,
                porte
            ):
                alarme, alerte, porte, lampe = activerAlarme(
                    alarme,
                    alerte,
                    porte,
                    lampe
                )

            else:
                print("\nL'alarme reste desactivee.")

        elif choix == 2:
            print("\nAucune verification effectuee.")

        else:
            print("\nChoix incorrect.")

    else:
        print("\nATTENTION !")
        print("Une intrusion a ete detectee.")
        print("Alarme : ACTIVE")

        print("\nVoulez-vous desactiver l'alarme ?\n")

        print("1. Oui")
        print("2. Non")

        choix = int(input("\nVotre choix : "))

        if choix == 1:
            alarme, alerte = desactiverAlarme(
                alarme,
                alerte
            )

        elif choix == 2:
            print("\nL'alarme reste active.")

        else:
            print("\nChoix incorrect.")

    return alarme, alerte, porte, lampe


# ============================================================
# FONCTION : CHANGER LE MODE
# ============================================================

def changerMode(mode, lampe, porte):
    print()
    print("========================================")
    print("          CHANGEMENT DE MODE")
    print("========================================")

    print("\nQuel mode voulez-vous utiliser ?\n")

    print("1. Normal")
    print("2. Nuit")
    print("3. Absence")

    choix = int(input("\nVotre choix : "))

    while choix < 1 or choix > 3:
        print("\nChoix incorrect.")
        choix = int(input("Veuillez choisir entre 1 et 3 : "))

    if choix == 1:
        mode = MODE_NORMAL

        print("\nMode Normal selectionne.")

    elif choix == 2:
        mode = MODE_NUIT

        lampe = 0

        print("\nMode Nuit selectionne.")
        print("Lampe : OFF")

    else:
        mode = MODE_ABSENCE

        lampe = 0
        porte = 0

        print("\nMode Absence selectionne.")
        print("Lampe : OFF")
        print("Porte : Fermee")

    return mode, lampe, porte


# ============================================================
# FONCTION : MENU SMART HOME
# ============================================================

def afficherMenu():
    print()

    print("1. Gerer la lampe")
    print("2. Gerer la porte")
    print("3. Afficher la temperature")
    print("4. Afficher la presence")
    print("5. Gerer l'alarme")
    print("6. Afficher l'etat de la maison")
    print("7. Changer le mode")
    print("8. Deconnexion")

    print("\n========================================")


# ============================================================
# PROGRAMME PRINCIPAL
# ============================================================

def main():

    temperature = 24.0

    lampe = 0
    porte = 0
    presence = 0

    alarme = 0
    alerte = 0

    mode = None

    # ========================================================
    # CONNEXION
    # ========================================================

    utilisateur = connexion()

    if utilisateur is None:
        print()
        print("========================================")
        print("          CONNEXION REFUSEE")
        print("========================================")

        print(
            "Nom d'utilisateur ou mot de passe incorrect."
        )

        print("\nLe programme va se fermer.")

        return

    # ========================================================
    # CONNEXION REUSSIE
    # ========================================================

    print(f"\nBienvenue {utilisateur} !")

    # ========================================================
    # CHOIX DU MODE
    # ========================================================

    print("\nQuel mode voulez-vous utiliser ?\n")

    print("1. Normal")
    print("2. Nuit")
    print("3. Absence")

    choix = int(input("\nVotre choix : "))

    while choix < 1 or choix > 3:
        print("\nChoix incorrect.")
        choix = int(input("Veuillez choisir entre 1 et 3 : "))

    if choix == 1:
        mode = MODE_NORMAL

    elif choix == 2:
        mode = MODE_NUIT

    else:
        mode = MODE_ABSENCE

    # ========================================================
    # MENU PRINCIPAL
    # ========================================================

    while True:

        afficherMenu()

        choix = int(input("\nVotre choix : "))

        # ====================================================
        # 1. LAMPE
        # ====================================================

        if choix == 1:
            lampe = gererLampe(
                lampe,
                alarme
            )

        # ====================================================
        # 2. PORTE
        # ====================================================

        elif choix == 2:
            porte = gererPorte(
                porte,
                alarme
            )

        # ====================================================
        # 3. TEMPERATURE
        # ====================================================

        elif choix == 3:
            temperature = gererTemperature(
                temperature
            )

        # ====================================================
        # 4. PRESENCE
        # ====================================================

        elif choix == 4:
            presence = gererPresence(
                presence
            )

        # ====================================================
        # 5. ALARME
        # ====================================================

        elif choix == 5:
            (
                alarme,
                alerte,
                porte,
                lampe
            ) = gererAlarme(
                alarme,
                alerte,
                porte,
                lampe,
                mode,
                presence
            )

        # ====================================================
        # 6. ETAT DE LA MAISON
        # ====================================================

        elif choix == 6:
            afficherEtatMaison(
                temperature,
                lampe,
                porte,
                presence,
                alerte,
                alarme,
                mode
            )

        # ====================================================
        # 7. CHANGER LE MODE
        # ====================================================

        elif choix == 7:

            if alarme:
                print()
                print("ATTENTION !")
                print("L'alarme est active.")
                print("Le changement de mode est bloque.")

            else:
                mode, lampe, porte = changerMode(
                    mode,
                    lampe,
                    porte
                )

        # ====================================================
        # 8. DECONNEXION
        # ====================================================

        elif choix == 8:
            print()
            print("========================================")
            print("             DECONNEXION")
            print("========================================")

            print(f"Au revoir {utilisateur} !")

            break

        # ====================================================
        # CHOIX INCORRECT
        # ====================================================

        else:
            print()
            print("Choix incorrect.")
            print("Veuillez choisir entre 1 et 8.")


# ============================================================
# LANCEMENT DU PROGRAMME
# ============================================================

if __name__ == "__main__":
    main()

