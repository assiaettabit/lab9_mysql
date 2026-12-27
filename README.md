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


## Étape 2 : Script de connexion avec pooling

Le fichier `db.py` crée un pool de 5 connexions à la base `universite`.

**Explication :**
- Le pooling réutilise des connexions déjà ouvertes au lieu d'en créer une à chaque demande.
- `get_conn()` fournit une connexion du pool.
- `autocommit=False` : les modifications doivent être validées avec `commit()`.
- `conn.close()` rend la connexion au pool.

**Test :**

```python
from db import get_conn
conn = get_conn()
print(conn.is_connected())
conn.close()
```

**Résultat :** `True`, la connexion fonctionne.

![Étape 2](etape2.png)


## Étape 3 : ORM SQLAlchemy

Le fichier `models.py` définit les modèles : `Etudiant`, `Professeur`, `Cours`, `Enseignement`, `Inscription` et `Examen`.

**Explication :**
- L'ORM permet de manipuler les tables comme des classes Python.
- `ForeignKey` relie les tables et `relationship` permet de naviguer entre les objets.
- `Session` servira aux opérations CRUD.

**Création des tables :**

```python
from models import Base, engine
Base.metadata.create_all(engine)
```

`create_all` crée uniquement les tables absentes (ici `examen`) sans modifier les tables existantes.

**Résultat :** la base `universite` contient les tables des six modèles.

![Étape 3](etape3.png)


## Étape 4 : CLI Python avec Click

Le fichier `cli.py` permet de gérer les cours depuis le terminal.

**Commandes :**

```bat
python cli.py add-course "Programmation Python"
python cli.py list-courses
python cli.py update-course 3 "Python Avancé"
python cli.py delete-course 3
```

**Explication :**
- `add-course` : ajoute un cours (3 crédits par défaut).
- `list-courses` : affiche tous les cours.
- `update-course` : modifie le titre d'un cours à partir de son id.
- `delete-course` : supprime un cours à partir de son id.

**Correction :** la colonne `code` étant obligatoire et unique, le script génère un code automatiquement (option `--code` possible).

**Résultat :** l'ajout, l'affichage, la modification et la suppression fonctionnent.

![Étape 4](etape4.png)

## Étape 5 : Automatisation du backup via Python

Le script `backup.py` appelle `mysqldump` pour sauvegarder la base `universite`.

```bat
python backup.py
dir dump_*
```

**Explication :**
- Le nom du fichier contient la date et l'heure, donc chaque sauvegarde est conservée.
- `--routines` et `--triggers` incluent les procédures, fonctions et déclencheurs.
- `check=True` arrête le script si `mysqldump` échoue.

**Résultat :** le fichier `dump_universite_20261227_095031.sql` a été créé.

![Étape 5](etape5.png)


## Étape 6 : Administration avec MySQL Workbench

**1. Connexion :** instance locale `MySQL80`.

**2. État du serveur :** la page Server Status affichait l'erreur `Unable to execute command chcp` (variable PATH). Les informations ont été obtenues en SQL :

```sql
SHOW GLOBAL STATUS WHERE Variable_name IN
('Uptime','Threads_connected','Threads_running','Questions','Slow_queries');
```

![État du serveur](etape6_status.png)

**3. Performance Dashboard :** suivi du trafic réseau, de l'activité MySQL et d'InnoDB.

![Dashboard](etape6_dashboard.png)

**4. Utilisateur applicatif :** `lab9_user@localhost`, avec des droits limités à la base `universite`.

```sql
GRANT SELECT, INSERT, UPDATE, DELETE
ON universite.* TO 'lab9_user'@'localhost';
```

![Utilisateur](etape6_user.png)

**5. Export et import :** la base `universite` a été exportée dans `export_universite.sql`, puis importée dans `universite_test`.

![Export](etape6_export.png)
![Import](etape6_import.png)

## Étape 7 : Livrables

**Fichiers Python :** `db.py`, `models.py`, `cli.py`, `backup.py`.

**Captures Workbench :** Performance Dashboard et création de l'utilisateur (voir étape 6).

**Script de test :** `test.bat`

```bat
test.bat
```

Le script :
1. ajoute un cours avec la CLI et affiche la liste ;
2. sauvegarde la base `universite` avec `backup.py` ;
3. restaure le dump dans `universite_test` ;
4. affiche les cours restaurés.

**Résultat :** le cours `Cours Test` est présent dans `universite_test`, la restauration fonctionne.

![Étape 7](etape7.png)
