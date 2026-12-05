import math
from random import shuffle
import pygame

# ==========================================
# INITIALISATION PYGAME
# ==========================================

pygame.init()
LARGEUR = 1000
HAUTEUR = 800
ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
pygame.display.set_caption("Jeu de bataille")
horloge = pygame.time.Clock()
police = pygame.font.SysFont("arial", 25)
petite_police = pygame.font.SysFont("arial", 18)
grande_police = pygame.font.SysFont("arial", 36)
police_carte = pygame.font.SysFont("arial", 45, bold=True)
VERT = (109, 205, 133)
VERT_FONCE = (62, 97, 33)
BLANC = (255, 255, 255)
NOIR = (30, 30, 30)
ROUGE = (250, 140, 123)
OR = (240, 190, 70)
GRIS_FONCE = (110, 110, 110)
COULEURS = ("trèfle", "carreau", "coeur", "pique")
VALEURS = list(range(2, 15))
FIGURES = {
    11: ("Valet", "V"),
    12: ("Dame", "D"),
    13: ("Roi", "R"),
    14: ("As", "A"),
}
SYMBOLES = {
    "coeur": "♥",
    "carreau": "♦",
    "trèfle": "♣",
    "pique": "♠",
}

# ==========================================
# VARIABLES DU JEU
# ==========================================

jeu = []
score1 = 0
score2 = 0
temp = 0
carte1 = None
carte2 = None
message = "Bienvenue dans le jeu de bataille !"
partie_terminee = False
animation_active = False
animation_debut = 0
animation_duree = 600
vainqueur = 0
effet_debut = 0
effet_duree = 1500

# ==========================================
# FONCTIONS DU JEU
# ==========================================

def libelle_valeur(valeur, court=False):
    """Renvoie l'affichage d'une valeur de carte (complet ou abrégé)."""
    if valeur in FIGURES:
        complet, abrege = FIGURES[valeur]
        return abrege if court else complet
    return str(valeur)

def nom_carte(carte):
    """Renvoie le nom complet d'une carte."""
    valeur, couleur = carte
    return f"{libelle_valeur(valeur, court=False)} de {couleur}"

def partager_points_attente():
    """Répartit équitablement les points en attente entre les deux joueurs."""
    global score1, score2, temp
    if temp > 0:
        score1 += temp // 2
        score2 += temp // 2
        temp = 0

def nouvelle_partie():
    """Initialise une nouvelle partie."""
    global jeu, score1, score2, temp
    global carte1, carte2, message
    global partie_terminee
    global animation_active, vainqueur
    global animation_debut, effet_debut

    jeu = [(v, c) for c in COULEURS for v in VALEURS]
    shuffle(jeu)
    score1 = 0
    score2 = 0
    temp = 0
    carte1 = None
    carte2 = None
    message = "Que le meilleur gagne !"
    partie_terminee = False
    animation_active = False
    vainqueur = 0
    animation_debut = 0
    effet_debut = 0

def tirer():
    """Tire une carte et la retire du jeu."""
    return jeu.pop()

def duel():
    """Tire deux cartes et détermine le vainqueur."""
    global carte1, carte2
    global score1, score2, temp
    global message, partie_terminee
    global animation_active, animation_debut
    global vainqueur, effet_debut

    if len(jeu) < 2:
        partager_points_attente()
        partie_terminee = True
        message = "Fin de partie !"
        return
    carte1 = tirer()
    carte2 = tirer()
    points = carte1[0] + carte2[0]
    vainqueur = 0
    if carte1[0] == carte2[0]:
        temp += points
        message = "Bataille ! Les points sont en attente."
        if len(jeu) == 0:
            partager_points_attente()
            partie_terminee = True
            message = "Égalité finale : les points sont partagés !"
    elif carte1[0] > carte2[0]:
        score1 += points + temp
        temp = 0
        vainqueur = 1
        message = "Le joueur 1 remporte le duel !"
    else:
        score2 += points + temp
        temp = 0
        vainqueur = 2
        message = "Le joueur 2 remporte le duel !"
    if len(jeu) == 0:
        partie_terminee = True
    animation_active = True
    animation_debut = pygame.time.get_ticks()
    effet_debut = animation_debut + animation_duree

# ==========================================
# FONCTIONS GRAPHIQUES
# ==========================================

def afficher_texte(texte, x, y, fonte, couleur=BLANC, centre=False):
    image = fonte.render(texte, True, couleur)
    rect = image.get_rect(center=(x, y)) if centre else image.get_rect(topleft=(x, y))
    ecran.blit(image, rect)

def dessiner_bouton(texte, rectangle, couleur, actif=True):
    couleur_fond = couleur if actif else GRIS_FONCE
    pygame.draw.rect(ecran, couleur_fond, rectangle, border_radius=12)
    pygame.draw.rect(ecran, BLANC, rectangle, 2, border_radius=12)
    image = police.render(texte, True, BLANC if actif else (220, 220, 220))
    position = image.get_rect(center=rectangle.center)
    ecran.blit(image, position)

def dessiner_carte(carte, x, y, largeur=135, face=True):
    """Dessine une carte sur une surface puis l'affiche."""
    hauteur = 185
    if largeur < 2:
        return
    surface = pygame.Surface((135, hauteur))
    surface.fill(BLANC)
    pygame.draw.rect(surface, BLANC, (0, 0, 135, hauteur), 3, border_radius=12)
    if face and carte is not None:
        valeur, couleur = carte
        couleur_texte = ROUGE if couleur in ("coeur", "carreau") else NOIR
        nom = libelle_valeur(valeur, court=True)
        image = police_carte.render(nom, True, couleur_texte)
        surface.blit(image, (12, 10))
        symbole = SYMBOLES[couleur]
        image = grande_police.render(symbole, True, couleur_texte)
        surface.blit(image, (42, 65))
        image = petite_police.render(couleur.upper(), True, couleur_texte)
        surface.blit(image, (15, 145))
    else:
        surface.fill(VERT_FONCE)
        pygame.draw.rect(surface, OR, (5, 5, 125, 175), 3, border_radius=10)
        image = grande_police.render("?", True, OR)
        position = image.get_rect(center=(67, 92))
        surface.blit(image, position)
    surface_reduite = pygame.transform.smoothscale(surface, (largeur, hauteur))
    position_x = x + (135 - largeur) // 2
    ecran.blit(surface_reduite, (position_x, y))

def afficher_carte_animee(carte, x, y, maintenant):
    """Anime le retournement d'une carte par variation de largeur."""
    progression = min(1.0, (maintenant - animation_debut) / animation_duree)
    if progression < 0.5:
        largeur = int(135 * (1 - progression * 2))
        face = False
    else:
        largeur = int(135 * (progression - 0.5) * 2)
        face = True
    dessiner_carte(carte, x, y, largeur, face)

def dessiner_effet_victoire(x, y, maintenant):
    """Dessine un contour animé autour de la carte gagnante."""
    temps = maintenant - effet_debut
    if temps < 0 or temps > effet_duree:
        return
    epaisseur = 3 + int(2 * abs(math.sin(temps / 180)))
    pygame.draw.rect(ecran, ROUGE, (x - 8, y - 8, 151, 201), epaisseur, border_radius=16)

def afficher_interface():
    ecran.fill(VERT)
    maintenant = pygame.time.get_ticks()
    afficher_texte("JEU DE BATAILLE", LARGEUR // 2, 38, grande_police, NOIR, centre=True)
    pygame.draw.rect(ecran, VERT_FONCE, (60, 90, 380, 85), border_radius=12)
    pygame.draw.rect(ecran, VERT_FONCE, (560, 90, 380, 85), border_radius=12)
    afficher_texte("Joueur 1", 250, 112, police, centre=True)
    afficher_texte(f"{score1} points", 250, 148, grande_police, BLANC, centre=True)
    afficher_texte("Joueur 2", 750, 112, police, centre=True)
    afficher_texte(f"{score2} points", 750, 148, grande_police, BLANC, centre=True)
    afficher_texte("Joueur 1", 327, 235, police, centre=True)
    afficher_texte("Joueur 2", 667, 235, police, centre=True)
    if animation_active:
        afficher_carte_animee(carte1, 260, 270, maintenant)
        afficher_carte_animee(carte2, 600, 270, maintenant)
    else:
        dessiner_carte(carte1, 260, 270)
        dessiner_carte(carte2, 600, 270)
    if vainqueur == 1:
        dessiner_effet_victoire(260, 270, maintenant)
    elif vainqueur == 2:
        dessiner_effet_victoire(600, 270, maintenant)
    afficher_texte(f"Points en attente : {temp}", LARGEUR // 2, 502, police, NOIR, centre=True)
    afficher_texte(f"Cartes restantes : {len(jeu)}", LARGEUR // 2, 535, petite_police, centre=True)
    afficher_texte(message, LARGEUR // 2, 572, police, NOIR, centre=True)
    peut_jouer = not partie_terminee and not animation_active
    dessiner_bouton("Jouer un duel", bouton_jouer, (109, 205, 133), actif=peut_jouer)
    dessiner_bouton("Recommencer", bouton_recommencer, (250, 140, 123), actif=True)
    if partie_terminee:
        if score1 > score2:
            resultat = "Victoire du joueur 1 !!!"
        elif score2 > score1:
            resultat = "Victoire du joueur 2 !!!"
        else:
            resultat = "Match nul !"
        afficher_texte(resultat, LARGEUR // 2, 720, grande_police, NOIR, centre=True)
    pygame.display.flip()

# ==========================================
# BOUTONS
# ==========================================

bouton_jouer = pygame.Rect(200, 620, 250, 50)
bouton_recommencer = pygame.Rect(550, 620, 250, 50)

# ==========================================
# PROGRAMME PRINCIPAL
# ==========================================

nouvelle_partie()
continuer = True
while continuer:
    maintenant = pygame.time.get_ticks()
    if animation_active and maintenant - animation_debut >= animation_duree:
        animation_active = False
    for evenement in pygame.event.get():
        if evenement.type == pygame.QUIT:
            continuer = False
        if evenement.type == pygame.MOUSEBUTTONDOWN:
            if bouton_jouer.collidepoint(evenement.pos):
                if not partie_terminee and not animation_active:
                    duel()
            if bouton_recommencer.collidepoint(evenement.pos):
                nouvelle_partie()
    afficher_interface()
    horloge.tick(60)

pygame.quit()