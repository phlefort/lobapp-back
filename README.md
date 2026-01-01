# LobApp Backend

API REST performante pour le projet LobApp, construite avec **FastAPI**. Elle expose les données législatives et parlementaires réconciliées, permettant une exploration avancée des dossiers, acteurs, et amendements.

## Stack Technique

- **Framework** : FastAPI
- **Langage** : Python 3.x
- **Base de Données** : SQLite (via `aiosqlite` pour l'asynchrone)
- **ORM** : SQLModel (wrapper autour de SQLAlchemy)
- **Serveur** : Uvicorn
- **Documentation** : Swagger UI / ReDoc (intégré à FastAPI)

## Architecture du Projet

```
lobapp-back/
├── main.py              # Point d'entrée de l'application FastAPI
├── database.py          # Configuration de la connexion DB (AsyncSession)
├── models.py            # Définitions des modèles SQLModel
├── routers/             # Endpoints de l'API
│   ├── acteurs.py       # Liste et détails des acteurs politiques
│   ├── dossiers.py      # Dossiers législatifs
│   ├── monitoring.py    # Health checks et statistiques
│   └── search.py        # Recherche full-text (FTS5)
├── requirements.txt     # Dépendances Python
├── setup_fts.py         # Script de configuration FTS5
└── venv/                # Environnement virtuel Python
```

## Modèles de Données

Le backend utilise **SQLModel** pour définir 5 tables principales :

### `Actor`
Représente un acteur politique (député, sénateur).
- `uid`: Identifiant unique (clé primaire)
- `nom`: Nom de famille
- `prenom`: Prénom
- `civ`: Civilité

### `LegislativeFile`
Dossier législatif parlementaire.
- `id`: Identifiant unique
- `nor_code`: Code NOR optionnel
- `title`: Titre du dossier
- `normalized_title`: Titre normalisé pour la recherche

### `Amendment`
Amendement législatif.
- `id`: Identifiant unique
- `legislative_file_id`: Référence au dossier législatif
- `numero`: Numéro de l'amendement
- `objet`: Objet de l'amendement
- `dispositif`: Texte du dispositif
- `sort`: Statut de l'amendement
- `date_depot`: Date de dépôt

### `AmendmentAuthor`
Table de liaison entre amendements et acteurs (relation many-to-many).
- `id`: Identifiant unique
- `amendment_id`: Référence à l'amendement
- `actor_uid`: Référence à l'acteur

### `QuestionParlementaire`
Questions parlementaires posées par les acteurs.
- `id`: Identifiant unique
- `numero`: Numéro de la question
- `question_texte`: Texte de la question
- `reponse_texte`: Texte de la réponse
- `date_question`: Date de la question
- `actor_uid`: Référence à l'acteur auteur

## API Endpoints

### `/acteurs`

#### `GET /acteurs/`
Liste paginée des acteurs politiques avec recherche optionnelle.

**Paramètres de requête** :
- `q` (optionnel) : Terme de recherche (nom ou prénom)
- `page` (défaut: 1) : Numéro de page
- `per_page` (défaut: 20) : Nombre de résultats par page

**Réponse** :
```json
{
  "actors": [...],
  "total": 577,
  "page": 1,
  "per_page": 20,
  "total_pages": 29
}
```

#### `GET /acteurs/{actor_id}`
Détails d'un acteur avec statistiques agrégées.

**Réponse** :
```json
{
  "actor": {
    "uid": "PA123456",
    "nom": "Dupont",
    "prenom": "Marie",
    "civ": "Mme"
  },
  "stats": {
    "amendments_count": 45,
    "questions_count": 12
  }
}
```

### `/dossiers`
Endpoints pour consulter les dossiers législatifs.

### `/search`
Recherche full-text utilisant les capacités FTS5 de SQLite pour des requêtes rapides sur les titres et descriptions.

### `/monitoring`
Health checks et statistiques système pour le monitoring de l'application.

## Installation et Démarrage

### Prérequis
- Python 3.8 ou supérieur
- SQLite 3

### Installation

```bash
# Cloner le dépôt
git clone git@github.com:phlefort/lobapp-back.git
cd lobapp-back

# Créer et activer l'environnement virtuel
python -m venv venv
.\venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Installer les dépendances
pip install -r requirements.txt
```

### Configuration

La base de données SQLite est automatiquement créée au démarrage si elle n'existe pas. Les tables sont créées via SQLModel lors de l'événement `startup`.

### Démarrage du serveur

```bash
# Mode développement avec rechargement automatique
python -m uvicorn main:app --reload --port 8001

# Mode production
python -m uvicorn main:app --host 0.0.0.0 --port 8001
```

L'API est accessible sur `http://localhost:8001`.

## Documentation Interactive

FastAPI génère automatiquement une documentation interactive :

- **Swagger UI** : [http://localhost:8001/docs](http://localhost:8001/docs)
- **ReDoc** : [http://localhost:8001/redoc](http://localhost:8001/redoc)

Ces interfaces permettent de tester directement tous les endpoints de l'API.

## CORS

Le middleware CORS est configuré en mode permissif pour le développement (`allow_origins=["*"]`). En production, il est recommandé de restreindre les origines autorisées.

## Connexion avec le Frontend

Le frontend (`lobapp-front`) consomme cette API. Par défaut, il se connecte à `http://127.0.0.1:8001`.

## Structure de la Base de Données

La base de données `legi_data.db` est alimentée par le projet `lobapp-transformation` qui réconcilie les données brutes de l'Assemblée Nationale, du Sénat et de la HATVP.

## Liens Utiles

- **Documentation LobApp** : [lobapp-documentation](https://github.com/phlefort/lobapp-documentation)
- **Frontend LobApp** : [lobapp-front](https://github.com/phlefort/lobapp-front)
- **Transformation** : [lobapp-transformation](https://github.com/phdlefort-lcdp/lobapp-transformation)
