# EduStack

Application web de gestion scolaire construite avec Flask, MySQL (ou SQLite pour les tests) et JavaScript natif.

## Démarrer l’application

Python 3.10 ou plus récent est requis.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python index.py
```

Ouvrir ensuite <http://127.0.0.1:5000>. MySQL est le moteur par défaut. Le schéma de l’application est initialisé sans supprimer les tables ou les données existantes. Pour les tests, SQLite est sélectionnable avec `DB_ENGINE=sqlite`.

## Accéder à l’administration

1. Ouvrir <http://127.0.0.1:5000/login>.
2. Saisir `admin@edustack.com` comme adresse courriel.
3. En installation SQLite neuve, saisir `Admin123!` comme mot de passe du compte de démonstration. Sur MySQL, utiliser le mot de passe de l’administrateur déjà enregistré.
4. Après connexion, l’administrateur est redirigé vers le tableau de bord.
5. Utiliser « Déconnexion » dans le menu pour fermer la session.

Pour créer et gérer les comptes :

1. Se connecter avec un compte administrateur.
2. Ouvrir « Accès » dans le menu latéral.
3. Ajouter un compte Administrateur, Enseignant ou Étudiant. Les comptes enseignants et étudiants doivent être associés à un profil existant (un courriel identique est associé automatiquement).

Définir une clé `EDUSTACK_SECRET_KEY` propre à l’installation avant de démarrer l’application pour sécuriser les sessions.

## Connexion MySQL

Définir les variables suivantes avant le démarrage :

```powershell
$env:DB_ENGINE="mysql"
$env:MYSQL_HOST="localhost"
$env:MYSQL_PORT="3306"
$env:MYSQL_USER="root"
$env:MYSQL_PASSWORD="mot-de-passe"
$env:MYSQL_DATABASE="Gestion-des-Etudiant"
python index.py
```

## Modules disponibles

- Étudiants et enseignants : consultation, recherche, création, modification et suppression.
- Cours et inscriptions : attribution aux enseignants et aux étudiants.
- Présences, frais et paiements : suivi des statuts, paiements et soldes.
- Évaluations, travaux et récompenses : notes, moyenne, attributions, progression et points.
- Messages : réception, envoi, lecture et suppression.
- Comptes et rôles : Administrateur, Enseignant et Étudiant, avec restrictions d’accès.
- Rapports : export CSV et impression depuis le navigateur.
- Paramètres de l’établissement et déconnexion.

## API

Les collections `students`, `teachers`, `courses`, `payments`, `fees`, `attendance`, `assessments`, `tasks`, `task_assignments`, `rewards` et `users` exposent les opérations CRUD sur `/api/<collection>` et `/api/<collection>/<id>`. Les droits et données retournées sont limités au rôle connecté.

- `GET /api/dashboard` fournit les statistiques calculées et les résultats pour le graphique.
- `POST /api/tasks/<id>/assign` attribue un travail à une liste d’étudiants.
- `/api/messages` gère les messages du compte connecté; `/api/settings` gère les paramètres administratifs.
- `GET /api/reports/<collection>` génère un export CSV.
- Les cours référencent un enseignant; les inscriptions relient étudiants et cours dans `student_courses`. Les frais sont rapprochés des paiements via `fee_id`.

## Organisation et tests

- `app/db.py` : schémas SQLite/MySQL et migrations non destructives.
- `app/routes.py` : authentification, autorisations, pages et API REST.
- `app/services.py` : validation, accès aux données et statistiques.
- `app/templates/` et `app/static/` : interface responsive et client Fetch API.
- `tests/test_api.py` : tests des opérations métier, rôles et rapports.

Lancer les tests avec `python -m unittest discover -s tests -v`.
