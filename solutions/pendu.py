import turtle as tu
from random import choice

# ==========================================
# CONSTANTES
# ==========================================

MOTS = ["ananas", "python", "tortue", "variable", "fonction",
        "boucle", "liste", "clavier", "ordinateur", "programme"]
ALPHABET = [chr(i) for i in range(97, 123)]
NB_ERREURS_MAX = 9

# ==========================================
# VARIABLES DU JEU
# ==========================================

mot_choisi = ""
mot_actuel = ""
lettres_jouees = []
nb_erreurs = NB_ERREURS_MAX
message = ""
partie_terminee = False

# ==========================================
# FONCTIONS DU JEU
# ==========================================

def nouvelle_partie() -> None:
    """Choisit un mot au hasard et remet toutes les variables à zéro."""
    global mot_choisi, mot_actuel, lettres_jouees, nb_erreurs, message, partie_terminee
    mot_choisi = choice(MOTS)
    mot_actuel = "-" * len(mot_choisi)
    lettres_jouees = []
    nb_erreurs = NB_ERREURS_MAX
    message = "Tape une lettre au clavier."
    partie_terminee = False

def remplace(reference: str, actuel: str, lettre: str) -> str:
    """Renvoie actuel mis à jour avec lettre, ou None si lettre n'est pas dans reference."""
    if lettre in reference:
        liste_actuel = list(actuel)
        for i in range(len(reference)):
            if reference[i] == lettre:
                liste_actuel[i] = lettre
        return "".join(liste_actuel)
    else:
        return None

def proposer(lettre: str) -> None:
    """Joue un tour avec la lettre proposée et met à jour l'état de la partie."""
    global mot_actuel, nb_erreurs, message, partie_terminee
    if lettre not in ALPHABET:
        message = "Tape une lettre minuscule sans accent."
    elif lettre in lettres_jouees:
        message = f"Tu as déjà joué la lettre {lettre}."
    else:
        lettres_jouees.append(lettre)
        resultat = remplace(mot_choisi, mot_actuel, lettre)
        if resultat is None:
            nb_erreurs -= 1
            message = f"Raté ! Il te reste {nb_erreurs} erreur(s) possible(s)."
        else:
            mot_actuel = resultat
            message = "Bien joué !"
        if mot_actuel == mot_choisi:
            message = f"Bravo, tu as trouvé le mot {mot_choisi} !"
            partie_terminee = True
        elif nb_erreurs == 0:
            message = f"Perdu ! Le mot était {mot_choisi}."
            partie_terminee = True

# ==========================================
# FONCTIONS GRAPHIQUES
# ==========================================

def dessiner(tour: int) -> None:
    """Dessine le pendu jusqu'à l'étape tour (de 0 à 9),
    à partir de la position actuelle de la tortue."""
    bras = 30
    jambe = 50
    tronc = 70
    tete = 40

    if tour > 0:
        tu.pencolor("black")
        tu.pensize(4)
        # potence partie horizontale
        tu.forward(100)
        tu.left(180)
        tu.forward(50)
    if tour > 1:
        # potence partie verticale
        tu.right(90)
        tu.forward(200)
    if tour > 2:
        # potence partie oblique et corde
        tu.left(70)
        tu.forward(70)
        tu.left(110)
        tu.forward(50)
    if tour > 3:
        tu.pencolor("red")
        tu.pensize(2)
        # positionnement au-dessus de la tête
        tu.penup()
        tu.right(45)
        tu.forward(0.7 * tete)
        tu.left(45)
        tu.pendown()
        # tête
        tu.circle(tete / 2)
    if tour > 4:
        # positionnement à la base de la tête
        tu.penup()
        tu.forward(tete / 2)
        tu.left(90)
        tu.forward(tete / 2)
        tu.right(90)
        tu.pendown()
        # tronc
        tu.forward(tronc)
    if tour > 5:
        # jambe droite
        tu.right(20)
        tu.forward(jambe)
    if tour > 6:
        # retour à la base du tronc
        tu.penup()
        tu.right(180)
        tu.forward(jambe)
        tu.pendown()
        # jambe gauche
        tu.right(140)
        tu.forward(jambe)
    if tour > 7:
        # positionnement à la base des bras
        tu.penup()
        tu.left(180)
        tu.forward(jambe)
        tu.right(20)
        tu.forward(tronc - 20)
        tu.pendown()
        # bras gauche
        tu.right(90)
        tu.forward(bras)
    if tour > 8:
        # retour au milieu des bras
        tu.penup()
        tu.left(180)
        tu.forward(bras)
        tu.pendown()
        # bras droit
        tu.forward(bras)

def ecrire(texte: str, x: int, y: int, taille: int, couleur: str) -> None:
    """Écrit un texte centré au point (x, y)."""
    tu.penup()
    tu.goto(x, y)
    tu.pencolor(couleur)
    tu.write(texte, align="center", font=("Arial", taille, "normal"))

def afficher() -> None:
    """Efface la fenêtre puis redessine tout : pendu, mot, lettres, messages."""
    tu.reset()
    tu.hideturtle()
    # la potence commence en bas à gauche du centre
    tu.penup()
    tu.goto(-60, -60)
    tu.pendown()
    dessiner(NB_ERREURS_MAX - nb_erreurs)
    ecrire(" ".join(mot_actuel), 0, -140, 30, "black")
    ecrire("Lettres jouées : " + " ".join(sorted(lettres_jouees)), 0, -180, 14, "gray")
    ecrire(message, 0, -225, 16, "darkred")
    if partie_terminee:
        ecrire("Appuie sur Entrée pour rejouer.", 0, -260, 14, "black")
    tu.update()

# ==========================================
# GESTION DU CLAVIER
# ==========================================

def appui_touche(evenement) -> None:
    """Appelée automatiquement à chaque touche appuyée dans la fenêtre."""
    if partie_terminee:
        if evenement.keysym == "Return":
            nouvelle_partie()
    elif evenement.char != "":      # on ignore Maj, Ctrl, flèches...
        proposer(evenement.char)
    afficher()

# ==========================================
# PROGRAMME PRINCIPAL
# ==========================================

if __name__ == "__main__":
    tu.setup(600, 600)
    tu.title("Jeu du pendu")
    tu.tracer(0)        # dessin instantané, affiché par tu.update()
    nouvelle_partie()
    afficher()
    tu.getcanvas().bind("<KeyPress>", appui_touche)
    tu.listen()         # la fenêtre reçoit les touches du clavier
    tu.mainloop()       # attend les événements jusqu'à la fermeture