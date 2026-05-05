from random import randint
from openpyxl import load_workbook 
# a>b>d>c


a=5 #gain quand je trahi et l'autre coopere
b=3 #gain quand les deux coopere
c=0 #gain quand je me fais trahir
d=1 #gain quand les deux trahi
mgain= [[b,b],[c,a],[a,c],[d,d]]


# Définition des stratégies des joueurs
# type 1 à 8
def joueur(type, tour,coupprecedent, trahi=False):
    res=0
    if type==1: #Joueur 1 coopère ou trahit aléatoirement
        res= randint(0,1)
    elif type==2: #Joueur 2 trahit une fois sur deux
        res= tour %2
    elif type==3:#Joueur 3 coopère une fois sur deux
        res= (tour+1)%2
    elif type==4: #Joueur 4 trahit toujours
        res =1 
    elif type==5:#Joueur 5 coopère toujours
        res= 0 
    elif type ==6: #Joueur 6 copie le coup précédent
        if tour==0:
            res= randint (0,1)
        else: 
            res= coupprecedent
    elif type==7: # Joueur 7 s'il se fait trahir une fois il trahit tout le temps 
        if tour != 0 and coupprecedent == 1:
            trahi = True
        if trahi:
            res = 1
        else:
            res = 0
    elif type==8: # tricheur/omniscient 
        res=0 # par défaut/ pour le joueur 8 vs joueur 8,vs7 et 6 
    return res 


# Duel entre deux joueurs    
def duel(joueur1, joueur2,nbtours):
    score1, score2=0,0 # initialisation des scores 
    derniercoup1=0
    derniercoup2=0
    trahi1 = False
    trahi2 = False
    
    for i in range (nbtours):
        # Actions de base
        actions1= joueur(joueur1,i,derniercoup2, trahi1)
        actions2= joueur(joueur2,i,derniercoup1, trahi2)
        # Mise à jour des derniers coups
        derniercoup1=actions1
        derniercoup2=actions2
             
        # Gestion du joueur omniscient (type 8)
        if joueur1 == 8 and joueur2 != 8 and joueur2 !=6 and joueur2 !=7: # le joueur 8 est omniscient et veut maximiser son gain 
            if actions2==0: # maximise le gain à chaque tour
                actions1=1
            else:
                actions1=0 #actions1 = 1 if actions2 == 0 else 1  # maximise le gain à chaque tour
        elif joueur2 == 8 and joueur1 != 8 and joueur1 !=6 and joueur1 !=7:
            if actions1==0 :
                actions2=1
            else: 
                actions2=1 #actions2 = 1 if actions1 == 0 else 1  # maximise le gain
        else:
            actions1 = joueur(joueur1, i, derniercoup2, trahi1)
            actions2 = joueur(joueur2, i, derniercoup1, trahi2)

        # Joueur 7 trahison 
        if joueur1 == 7 and actions2 == 1:
            trahi1 = True
        if joueur2 == 7 and actions1 == 1:
            trahi2 = True
            
        # Détermination du gain pour ce tour      
        if actions1 ==0 and actions2== 0 :
            ligne=0
        elif actions1 ==0 and actions2 ==1 :
            ligne=1 
        elif actions1 ==1 and actions2 ==0 :
            ligne=2 
        else :
            ligne= 3 
        
        score1+=mgain[ligne][0]
        score2 += mgain[ligne][1]

    return score1, score2


# Tournoi complet entre tous les types de joueurs
types=[1,2,3,4,5,6,7,8]
def tournoi(nbtour):
    wb=load_workbook(filename="d:/FAC/L3/S2/Info/tableau.xlsx")
    ws= wb.active
    for i in types:
        #tournoi simple chacun affronte une fois chaque joueur 
        for j in range (i,9):
            if not i==j : 
                score1,score2 =duel(i,j,nbtour)
                ws.cell(row=i+1, column=j+1).value = score1
                ws.cell(row=j+1, column=i+1).value = score2
                print("Quand", i, "affronte", j, ", on obtient les scores suivants :", i, "a",score1, "et", j,"a", score2)
            else : #cas duel entre 2 meme type donc on fait la moyenne 
                score1,score2 =duel(i,j,nbtour)
                ws.cell(row=j+1, column=i+1).value = int((score2+score1)/2)
                print("Quand", i, "affronte", j, ", on obtient les scores suivants :", i, "a",score1, "et", j,"a", score2)
    wb.save("d:/FAC/L3/S2/Info/tableau2.xlsx")
    

# Lecture des scores depuis Excel et affichage
def lirescoresexcel(fichier):
    wb = load_workbook(filename=fichier)
    ws = wb.active
    scores = []
    # On parcourt les lignes des joueurs (1 à 8 → lignes 2 à 9)
    for i in range(2, 10):
        total = 0
        for j in range(2, 10):
            valeur = ws.cell(row=i, column=j).value
            total += valeur
        scores.append(total)
    return scores


import matplotlib.pyplot 
scores = lirescoresexcel("d:/FAC/L3/S2/Info/tableau2.xlsx")
joueurs = ["J1","J2","J3","J4","J5","J6","J7","J8"]
matplotlib.pyplot.bar(joueurs, scores)
matplotlib.pyplot.xlabel("Types de joueurs")
matplotlib.pyplot.ylabel("Score total")
matplotlib.pyplot.title("Résultats du tournoi du dilemme du prisonnier")
matplotlib.pyplot.show()


# Exécution du tournoi et affichage
tournoi(100)