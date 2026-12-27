# Lab 9 : Programmation avancée et administration

## Objectif
Mettre en place une intégration Python avec MySQL (connecteur natif et ORM), automatiser des tâches d'administration via des scripts CLI et découvrir les fonctions d'administration de MySQL Workbench.

## Étape 1 : Préparation de l'environnement Python

Commandes exécutées sous Windows (cmd) :

```bat
mkdir %USERPROFILE%\lab9
cd %USERPROFILE%\lab9
python -m venv venv
venv\Scripts\activate
pip install mysql-connector-python sqlalchemy pymysql click
pip list
```

**Explication :**
- L'environnement virtuel `venv` isole les bibliothèques de ce projet.
- `mysql-connector-python` : connecteur officiel MySQL.
- `SQLAlchemy` + `PyMySQL` : ORM et pilote de connexion.
- `Click` : création d'une interface en ligne de commande (CLI).

**Résultat :** les bibliothèques sont installées avec succès.

![Étape 1](etape1.png)
