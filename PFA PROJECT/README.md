# 📊 Analyse des Ventes — E-Commerce

> **`Mini-projet Python | Automatisation de l'analyse de données de ventes`**

---

## `👥 Membres du groupe`

| **`Nom`** |
|-----|
| Fadi Bouazizi |
| Salim Gharsa |
| Walid Mansour |

---

## `📋 Description`

Ce script Python automatise l'analyse des données de ventes d'une entreprise e-commerce à partir d'un fichier CSV. Il calcule les indicateurs financiers clés (CA Brut, CA Net, TVA, CA Total), identifie le produit le plus rentable, exporte les résultats, et génère des graphiques visuels.

---

## `📁 Fichiers générés`

| Fichier | Description |
|--------|-------------|
| `ventes.csv` | Fichier source généré automatiquement |
| `resultats_final.csv` | Résultats complets avec toutes les colonnes calculées |
| `graphiques_ventes.png` | Graphiques Matplotlib (CA Brut, CA Net, répartition) |

---

## `⚙️ Fonctionnalités`

-✅ Génération automatique du fichier `ventes.csv`

-✅ Lecture et traitement des données avec **CSV**

-✅ Calcul du **CA Brut (Prix × Quantité)**

-✅ Application des remises (%) pour obtenir le **CA Net**

-✅ Calcul de la **TVA (20%)** sur le **CA Net**

-✅ Calcul du **CA Total (CA Net + TVA)** 

-✅ Calcul du **`CA global de l’entreprise`**

-✅ Identification **du produit le plus rentable**

-✅ Export des résultats dans `resultats_final.csv`

-✅ Affichage des données dans une interface graphique **`(Tkinter)`**

-✅ Visualisation des données sous forme de tableau **`(Treeview)`**

-✅ Ajout de **`scrollbars`** (verticale et horizontale) dans les tableaux

-✅ Génération de graphiques avec **`Matplotlib`**

-✅ Sauvegarde des graphiques en image **`(graphiques_ventes.png)`**

-✅ Affichage des graphiques dans une seconde fenêtre **`(Tkinter)`**

-✅ Chargement et affichage dynamique de l’image avec **`Pillow`** dans la fenêtre de graphiques

---

## `🧰 Requirements`

>
>| Bibliothèque | Usage | Inclus dans Python ? |
>|---|---|---|
>| `csv` | Lecture et écriture de fichiers CSV | ✅ Oui (built-in) |
>| `os` | Gestion des fichiers | ✅ Oui (built-in) |
>| `matplotlib` | Génération des graphiques | ❌ À installer |
>| `pandas` | analyse des données et gestion des fichiers CSV | ❌ À installer |
>| `pillow` | traitement et affichage des images dans Tkinter | ❌ À installer |
---

# `⚠️⚠️Installation`

> tu peux installer les 3 bibliothèques nécessaires en utilisantune seule commande dans le terminal avec `pip`. Voici la commande à utiliser :
>```bash
>pip install matplotlib pandas Pillow
>```
### `sinon installer chaque bibliothèque individuellement :`
---
### `📊Matplotlib:`
>```bash
>pip install matplotlib
>```
>
> ⚠️ **Si vous utilisez Python 3 et que `pip` ne fonctionne pas**, essayez :
> ```bash
> pip3 install matplotlib
> ```
> ⚠️ **Si vous ne connait pas votre version de python et que `pip` ne fonctionne pas**, essayez :
> ```bash
> python -m pip install matplotlib
> ```
---

### ` 🐼Pandas:`
>```bash
>pip install pandas
>```
>⚠️ **Si vous utilisez Python 3 et que `pip` ne fonctionne pas**, essayez :
>```bash
>pip3 install pandas
>```
>⚠️ **Si vous ne connait pas votre version de python et que `pip` ne fonctionne pas**, essayez :
>```bash
>python -m pip install pandas
>```
---
### `🖼️Pillow:`
>```bash
>pip install Pillow
>```
>⚠️ **Si vous utilisez Python 3 et que `pip` ne fonctionne pas**, essayez :
>```bash
>pip3 install Pillow
>```
>⚠️ **Si vous ne connait pas votre version de python et que `pip` ne fonctionne pas**, essayez :
>```bash
>python -m pip install Pillow
>```

---
## `🚀 Lancement`
### `methode 1 : Lancer le script directement dans VS Code`
1. Ouvrez le projet dans **VS Code**
2. Ouvrez un terminal intégré (`Ctrl + `` ` ``)

3. Lancez le script :
   >```bash
   >python analyse_ventes.py
   >```
**ou simplemet cliquer sur le bouton `F5` pour lancer le script en mode debug.**

### `methode 2 : lancer le script en cliqunt sur le fihcer .vbs snans ouvrir le vs code `

**un fichier `lancer_script.vbs` est inclus dans le fichier de projet pour permettre de lancer le script sans ouvrir VS Code. Voici comment l'utiliser:**

1. Localisez le fichier `lancer_script.vbs` dans le dossier du projet.
2. Double-cliquez sur `lancer_script.vbs` pour exécuter le script `analyse_ventes.py` automatiquement. Cela ouvrira un terminal et exécutera le script sans nécessiter d'ouvrir VS Code.
et vous verrez les mêmes résultats que si vous aviez lancé le script depuis VS Code, y compris la création des fichiers CSV et l'affichage des graphiques.

---

## `📊 Exemple de sortie terminal`

**` en exécutant le script, vous verrez une sortie similaire à celle-ci dans le terminal :`**
<p align="center">
  <img src="images/2.png" width="1000">
</p>
 
 **` aussi que des messages de confirmation pour la création des fichiers CSV et du graphique : `**

<p align="center">
  <img src="images/6.png" width="900">
</p>

et maintenent, vous pouvez vérifier que les fichiers `ventes.csv`, `resultats_final.csv`, et `graphiques_ventes.png` ont été créés dans le dossier du projet.et deux fenetres s'ouvrent automatiquement pour afficher les résultats visuels.

## `📊 Résultats visuels`

 ### le script vous ouvre automatiquement une fenêtre pour afficher le graphique combiné montrant le CA Brut, le CA Net, et la répartition des ventes par produit. Voici un aperçu du graphique généré :
<p align="center">
  <img src="images/1.png" width="700">
</p>
 
### et une autre fenêtre s'ouvre pour afficher le tableau des resultats finaux de fichiers CSV `resultats_final.csv`et `ventes.csv` en deux onglets différents. Voici un aperçu de la fenêtre affichant les données :
**`ceci est un apercu de la fenetre affichant les données de resultats_final.csv :`**
<p align="center">
  <img src="images/8.png" width="900">
</p>

**`et ceci est un apercu de la fenetre affichant les données de ventes.csv :`**
<p align="center">
  <img src="images/7.png" width="900">
</p>

 **`Important :`**  les graphiques et les fenêtres de données sont générés automatiquement à chaque exécution du script, et ils reflètent les données actuelles du fichier `ventes.csv` et `resultats_final.csv`. Si vous modifiez les données dans l'un des deux fichiers ou si vous ajoutez de nouveaux produits, les graphiques et les tableaux seront mis à jour en conséquence lors de la prochaine exécution du script.et vous pouvez fermer les fenêtres de graphiques et de données une fois que vous avez terminé de les consulter. et si l'une des fenetres est fermée l'execution de programme se termine automatiquement et les deux fenetres seront fermées.

---
## `✏️ Ajouter un produit`
 
1. Assurez-vous d'être sur l'onglet **Ventes CSV**
2. Cliquez sur **➕ Ajouter un produit**
3. Remplissez les champs dans la boîte de dialogue : ID, Prix (€), Quantité, Remise (%)
4. Cliquez sur **✔ Ajouter** — le tableau, les fichiers CSV et le graphique sont mis à jour instantanément
> ⚠️ Validation : ID doit être un entier, Prix un décimal ≥ 0, Quantité un entier ≥ 0, Remise entre 0 et 100.
 <p align="center">
  <img src="images/10.png" width="200">
</p>

---
 
## `🗑 Supprimer un produit`
 
1. Assurez-vous d'être sur l'onglet **Ventes CSV**
2. Cliquez sur la ligne à supprimer (maintenez **Ctrl** ou **Shift** pour sélectionner plusieurs lignes)
3. Cliquez sur **🗑 Supprimer la sélection**
4. Confirmez la suppression — le tableau, les fichiers CSV et le graphique sont mis à jour instantanément
<p align="center">
  <img src="images/9.png" width="200">
</p>
---
 
## `💾 Persistance des données`
 
| Situation | Comportement |
|-----------|-------------|
| Premier lancement (pas de `ventes.csv`) | Créé automatiquement avec 5 produits initiaux |
| Relances suivantes | `ventes.csv` chargé tel quel — modifications conservées |
| Repartir de zéro | Supprimer `ventes.csv` puis relancer |
| `resultats_final.csv` | Toujours recalculé depuis `ventes.csv` actuel |
| `graphiques_ventes.png` | Toujours régénéré depuis `ventes.csv` actuel |
 
---

## `📐 Scalabilité`

Le script est conçu pour fonctionner **peu importe les valeurs** (prix, quantités, remises). Pour ajouter des produits, il suffit d'ajouter des entrées dans la liste `initial_data` dans le script — aucune autre modification n'est nécessaire.

---

## `🗂️ Structure du projet`
>initialement, le projet contient uniquement le script `analyse_ventes.py` et ce fichier `README.md`. Les autres fichiers (`ventes.csv`, `resultats_final.csv`, `graphiques_ventes.png`) sont générés automatiquement à l'exécution du script.
avant la première exécution, la structure du projet est la suivante :

```
projet-ventes/
│
├── analyse_ventes.py       # Script principal
└── README.md               # Ce fichier
```

>apres la première exécution, la structure du projet devient :

```
projet-ventes/
│
├── analyse_ventes.py       # Script principal
├── ventes.csv              # Généré à l'exécution
├── resultats_final.csv     # Généré à l'exécution
├── graphiques_ventes.png   # Généré à l'exécution
└── README.md               # Ce fichier
└── images/                 # Dossier contenant les captures d'écran
    ├── 1.png
    ├── 2.png
    ├── 6.png
    ├── 7.png
    └── 8.png
```