# CodeStart — Plateforme d'orientation tech

## Structure du projet
```
codestart/
├── backend/            ← API Python FastAPI
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── routes/
│   │   ├── filieres.py
│   │   ├── metiers.py
│   │   └── stats.py
│   └── data/
│       └── seed.py
└── frontend/           ← Site HTML/CSS/JS
    ├── index.html
    ├── css/
    │   ├── base.css
    │   ├── accueil.css
    │   ├── filiere.css
    │   └── components.css
    └── js/
        ├── app.js
        ├── three-bg.js
        ├── search.js
        ├── metiers.js
        └── modal.js
```

## Installation backend

### 1. Prérequis
- Python 3.10+
- XAMPP avec MySQL démarré
- phpMyAdmin accessible sur http://localhost/phpmyadmin

### 2. Installer les dépendances
```bash
cd backend
pip install fastapi uvicorn sqlalchemy pymysql python-dotenv pydantic
```

### 3. Créer la base de données
Dans phpMyAdmin, crée une base nommée `codestart`.

### 4. Lancer l'API
```bash
cd backend
python main.py
```
L'API sera accessible sur http://localhost:8000

### 5. Remplir la base de données (une seule fois)
```bash
cd backend
python data/seed.py
```

## Lancer le frontend
Ouvre simplement `frontend/index.html` dans ton navigateur.
Le frontend se connecte automatiquement à l'API sur http://localhost:8000.
