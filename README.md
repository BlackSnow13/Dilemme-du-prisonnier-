# ♟️ Simulation et Tournoi du Dilemme du Prisonnier en Python

> **Projet académique (L3 Économie-Gestion)** — Implémentation en Python d'une simulation de théorie des jeux non coopératifs pour analyser la performance de différentes stratégies comportementales lors d'un tournoi répété.

---

## 🚀 Contexte et Objectifs
Le **Dilemme du Prisonnier** est un modèle fondamental de la théorie des jeux non coopératifs illustrant le conflit entre rationalité individuelle et optimum collectif. 
L'objectif de ce projet est de simuler un tournoi fermé où 8 types de joueurs aux comportements différents s'affrontent sur plusieurs tours, afin d'étudier quelle stratégie maximise le gain total à long terme.

---

## 🛠️ Stack Technique
* **Langage & Bibliothèques :** Python (`random`, `openpyxl`, `matplotlib`)
* **Concepts mobilisés :** 
  * Théorie des jeux (Équilibre de Nash, stratégies dominantes, absence de communication).
  * Programmation orientée logique (fonctions, boucles imbriquées, gestion des états conditionnels).
  * Automatisation et manipulation de fichiers Excel (`openpyxl` pour le stockage des scores de tournoi).
  * Visualisation de données (`matplotlib` pour la restitution graphique des performances).

---

## 📂 Architecture du Code et Fonctionnalités
Le script principal repose sur trois piliers logiques :
1. **La Matrice des Gains et les Stratégies (`Types 1 à 8`) :**
   * Définition de la matrice des gains standard.
   * Implémentation de 8 profils comportementaux distincts : des joueurs aléatoires, alternants, systématiques (toujours coopérer/trahir), adaptatifs (copie du coup précédent), rancuniers, jusqu'à un profil omniscient/tricheur.
2. **Le Moteur de Duel et le Tournoi :**
   * Fonction `duel` gérant les interactions bilatérales sur $N$ tours avec mise à jour dynamique des coups précédents et des états de rancune.
   * Fonction `tournoi` organisant les confrontations directes de tous les profils, calculant les moyennes en cas d'affrontement entre joueurs de même type, et exportant les résultats vers un fichier Excel structuré (`tableau2.xlsx`).
3. **Analyse et Restitution Graphique :**
   * Lecture automatisée des scores finaux depuis Excel et génération d'un graphique en barres (`matplotlib`) comparant l'efficacité globale de chaque stratégie.

---

## 📈 Résultats et Apports
* Le projet met en lumière le paradoxe du jeu non coopératif : bien que la trahison constitue une stratégie dominante individuelle à court terme, la dynamique des tournois répétés favorise la résilience des stratégies coopératives conditionnelles (comme la réciprocité).
* Ce travail démontre une capacité à traduire des concepts mathématiques et économiques théoriques en un script Python fonctionnel, automatisé et documenté.

---

## 👤 Auteur
* **Eric Lin** — Étudiant en Master 1 Data Sciences for Social Sciences (Université Paris Nanterre) & Licence en Économie-Gestion (Université Paris-Panthéon-Assas)
