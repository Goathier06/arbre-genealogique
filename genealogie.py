"""
Arbre généalogique
Auteurs : Godeau Gauthier, Jottrand Emilien
Date : du 4 novembre 2023 au 13 novembre 2023
Visualiseur d'arbre généalogique et de métriques généalogiques avec une interface
interactive permettant aux utilisateurs de visualiser et d'explorer un ensemble de données sur
plusieurs générations de personnes
Entrée : fichier json contenant les données généalogiques de plusieurs personnes
Résultats : Interface interactive permettant de visualiser l'arbre généalogique, le classement en fonction
            du nombre de descendants et le classement en fonction du nombre de générations qui suivent la personne
"""

import turtle
import tkinter
import json

'''fontions'''
def lire_fichier(chemin_du_fichier):
    """Extrait et retourne le contenu du fichier json"""
    with open(chemin_du_fichier, "r", encoding="utf-8") as f:
        fichier=f.read().strip() # attribution d'un nom au fichier nettoyé des caractères qui nous sont inutiles
        personnes=json.loads(fichier) # lecture des données du fichier
    return personnes
def construire_mapping(personnes):
    """Renvoie un dictionnaire qui mappe chaque nom de personne à une liste de ses enfants"""
    mapping={} # dictionnaire mappant parent (clé) à enfants (liste)
    for personne in personnes:
        mapping[personne['nom']]=personne['enfants'] # ajoute les enfants de la personne à sa liste
        for enfant in personne['enfants']:
            if enfant not in personne['nom']: # vérifie que tous prénoms sont dans les clés
                mapping[enfant] = [] # attribue à la personne sans enfant une liste vide
    return mapping
def compter_descendants_et_profondeur(nom, mapping, generation_courante=1):
    '''Reçoit un nom et renvoit son nombre total de descendants ainsi que le nombre de générations qui suivent la personne'''
    result = {'name':nom,'total_descendants': 0,'génération': 0}
    generation_max=[] # liste permettant trouver le nb de génération suivant la personne
    if mapping[nom] == []:
        result = result # renvoie les valeurs par défauts de total descendant et génération si pas d'enfant
    else:
        for enfant in mapping[nom]:
            rappel = compter_descendants_et_profondeur(enfant,mapping) # rappelle la fonction pour chaque enfant et stock ses valeurs dans rappel
            result['total_descendants'] += rappel['total_descendants'] + 1 # ajoute le nombre de descendants de son enfant en comptant ce dernier
            generation_max.append(rappel['génération']+1) # ajoute les générations de son enfant en comptant celle de ce dernier
        result['génération'] = max(generation_max) # choisis le chemin avec le plus de générations qui suivent la personne
    return result
def trier_par_selection(personnes, nb_desc_ou_gen):
    '''Tri la liste de personnes en fonction du nombre total de ses descendants ou du nombre de générations qui suivent cette personne'''
    if nb_desc_ou_gen:
        n=len(personnes)
        i=0
        while i < n-1:
            min=i # définit i comme composante du minimum de la liste
            j=i+1 # définit j comme composante suivant i
            while j<n:
                if personnes[j]['total_descendants'] == personnes[min]['total_descendants']: # vérifie si même nombre total de descendants
                    if personnes[j]['name'] < personnes[min]['name']: # classement par ordre alaphabétique
                        min=j # définit la composante du nouveau minimum de la liste comme étant j
                if personnes[j]['total_descendants'] < personnes[min]['total_descendants']:
                    min=j # définit la composante du nouveau minimum de la liste comme étant j
                j = j+1 # réitèration pour chaque composante suivant i
            personnes[min],personnes[i] = personnes[i],personnes[min] # place l'élément minimum de la liste devant l'élément i
            i = i+1 # réitération pour chaque composante de la liste
    if not nb_desc_ou_gen: # pareil que précédemment mais pour la génération
        n = len(personnes)
        i = 0
        while i < n - 1:
            min = i
            j = i + 1
            while j < n:
                if personnes[j]['total_descendants'] == personnes[min]['total_descendants']:
                    if personnes[j]['name'] < personnes[min]['name']:
                        min=j
                if personnes[j]['génération'] < personnes[min]['génération']:
                    min = j
                j = j + 1
            personnes[min], personnes[i] = personnes[i], personnes[min]
            i = i + 1
    return
def trouver_generation(mapping, tri,mapping_parents):
    '''Trouve la génération de chaque personne'''
    res = {}
    for i in mapping: # associe à tout le monde le chiffre 1 comme génération de base
        res[i] = 1
    liste_de_tous_les_enfants = []
    for personne in mapping : # crée une liste avec tous les enfants de personne
        for enfant in mapping[personne]:
            liste_de_tous_les_enfants.append(enfant)

    for personne in reversed(tri): # pour chaque personne de l'arbre, regarde ses enfants et ajoute 1 à leur génération
        for enfant in mapping[personne['name']] :
            res[enfant] = res[personne['name']]+1

    for personne in mapping_parents: # vérifie que chaque personne a bien la même génération que ses frères et soeurs
        for second in mapping_parents:
            for i in range(len(mapping_parents[personne])):
                if mapping_parents[personne][i] in mapping_parents[second]:
                    res[personne] = max(res[personne],res[second])

    for personne in mapping :
        if personne not in liste_de_tous_les_enfants:
            res[personne] = res[mapping[personne][0]] -1 # attribue à ceux qui n'ont pas de parent la générétion de leurs enfants - 1
    return res
def visualisation (mapping, dicogen) :
    '''Permet d'afficher l'arbre lorsque l'on appuie sur le bouton'''
    dico_coordonnées = {} # dictionnaire de toutes les personnes associées aux coordonnées qu'elles prendront dans l'arbre
    for gen in dicogen :
        a = -80  # abscisse pour la 1ère personne d'une génération
        for personne in dicogen[gen] : # attribue des coordonnées à chaque personne de chaque génération
            coordonnée = (a, int(gen)*(-40)+150) # ordonnée en fonction de la génération
            dico_coordonnées[personne] = coordonnée
            a+= 50 # augmente l'abscisse de 50 pour la personne suivante dans la même génération

    turtle.reset() # efface ce qu'il y avait d'écrit sur la fenêtre
    turtle.hideturtle() # cache la tortue

    for personne in dico_coordonnées: # écrit le nom de toutes les personnes du dictionnaire de coordonnées au coordonnées correspondantes
        turtle.up()
        turtle.goto(dico_coordonnées[personne][0], dico_coordonnées[personne][1])
        turtle.down()
        turtle.write(personne)

    for personne in mapping : # relie pour toutes les personnes de mapping, on regarde ses enfants et on les relie à leurs parents
        for enfant in mapping[personne]:
            turtle.up()
            turtle.goto(dico_coordonnées[personne][0] + 20, dico_coordonnées[personne][1] ) # va au parent
            turtle.down()
            turtle.goto(dico_coordonnées[enfant][0] + 20, dico_coordonnées[enfant][1] + 15 ) # relie jusqu'à l'enfant
def affichage_descendants (listedes) :
    ''''Affiche le texte des descendants triés par générations'''
    ligne_affichage = {} # associe à chaque personne la ligne sur laquelle leurs données seront écrites
    compteur = 0
    for i in listedes : # création d'un dictionnaire contenant le nom des personnes en clés et un nombre en valeur
        personne = i['name']
        ligne_affichage[personne] = compteur
        compteur += 1

    turtle.reset() # efface ce qu'il y avait d'écrit sur la fenêtre
    turtle.hideturtle() # cache la tortue
    turtle.up()
    turtle.goto(-100, 220)
    turtle.down()
    for personne in listedes : # prend les informations de chaque personne de la famille
        turtle.write((personne['name'] +' a '+ str(personne['total_descendants'])+' descendants sur ' + str(personne['génération']) + ' générations'))# imprime les informations avec le texte adéquat
        turtle.up()
        turtle.goto(-100, 200 - (int(ligne_affichage[personne['name']])*20))
        turtle.down()
def affichage_génération(listegen):
    '''Affiche le texte des descendants triés par nombre de descendants'''
    ligne_affichage = {}  # associe à chaque personne la ligne sur laquelle leurs données seront écrit
    compteur = 0
    for i in listegen: # création d'un dictionnaire contenant le nom des personnes en clés et un nombre en valeur
        personne = i['name']
        ligne_affichage[personne] = compteur
        compteur += 1

    turtle.reset() # efface ce qu'il y avait d'écrit sur la fenêtre
    turtle.hideturtle() # cache la tortue
    turtle.up()
    turtle.goto(-100, 220)
    turtle.down()
    for personne in listegen: # prend les informations de chaque personne de la famille
         turtle.write((personne['name'] + " a " + str(personne['total_descendants']) + ' descendants sur ' + str(personne['génération']) + ' générations' )) #imprime les informations avec le texte adéquat
         turtle.up()
         turtle.goto(-100, 200 - (int(ligne_affichage[personne['name']])*20))
         turtle.down()

'''code'''

fichier_personnes = lire_fichier(input('Insérez le chemin du fichier : '))
mapping = construire_mapping(fichier_personnes)
mapping_parents = {} # mappe chaque enfant à ses parents
liste_enfants = [] # liste de tous les enfants de la famille

for nom in mapping:
    for enfant in mapping[nom]:
        if enfant not in liste_enfants:
            liste_enfants.append(enfant)
for enfant in liste_enfants:
    mapping_parents[enfant] = []
for nom in mapping:
    for enfant in mapping[nom]:
        mapping_parents[enfant].append(nom)

tri = []

for nom in mapping:
    tri.append(compter_descendants_et_profondeur(nom,mapping)) # ajoute à la liste les métriques de chaques personne
liste = json.dumps(tri, ensure_ascii=False) # crée un objet json contenant la liste de métriques
with open('métriques.txt', 'w+', encoding="utf-8") as metriques:
    metriques.write(liste) # écrit la liste json dans un fichier
    metriques.close()

trier_par_selection(tri,nb_desc_ou_gen=False)
liste_triée_génération = tri
trier_par_selection(liste_triée_génération,nb_desc_ou_gen=True)
liste_triée_descendants = tri

dicogen = {} # dictionnaire qui attribue à chaque génération la liste de personne lui appartenant
gen_max = [] # liste permettant de trouver la génération max

for personne in trouver_generation(mapping,tri,mapping_parents):
    gen_max.append(trouver_generation(mapping,tri,mapping_parents)[personne])
for i in range(1,max(gen_max)+1):
    dicogen[i] = []
for personne in trouver_generation(mapping,tri,mapping_parents):
    dicogen[trouver_generation(mapping,tri,mapping_parents)[personne]].append(personne)

fenêtre = turtle.Screen() # création de la fêtre d'affichage
fenêtre.setup(width = 1.0, height = 0.945, startx=None, starty=0) # fonction faisant prendre toute la taille de l'écran à la fenêtre
fenêtre.title('Arbre généalogique') # fonction donnant un nom à la fenêtre
turtle.RawTurtle(fenêtre).ht() # fonction permettant d'afficher dans la même fenêtre turtle, l'affichage en tkinter
turtle.ht()
bouton_arbre = tkinter.Button(text = 'Arbre', command = lambda : visualisation(mapping, dicogen)) # création du bouton qui appelle la fonction de visualisation de l'arbre
bouton_descendants = tkinter.Button(text = 'Tri par descendants', command =lambda : affichage_descendants(liste_triée_descendants)) # création du bouton qui appelle la fonction qui écrit la liste triée des personnes en fonction de leur nombre de descendants
bouton_générations = tkinter.Button(text = 'Tri par génération', command = lambda : affichage_génération(liste_triée_génération)) # création du bouton qui appelle la fonction qui écrit la liste triée des personnes en fonction du nombre de génération les suivants

bouton_générations.pack() # affichage des boutons
bouton_arbre.pack()
bouton_descendants.pack()
turtle.done() # permet à la fenêtre de rester ouverte