# Job Selection System

Un système intelligent de sélection de candidats basé sur l'analyse OCR de CV et la recherche sémantique avec Elasticsearch.

## 🚀 Fonctionnalités

- **OCR de CV** : Extraction automatique du texte des CV PDF
- **Analyse intelligente** : Utilisation de l'API Groq pour structurer les données des CV
- **Recherche avancée** : Moteur de recherche sémantique avec Elasticsearch
- **Authentification JWT** : Système d'authentification sécurisé
- **Interface React** : Interface utilisateur moderne et responsive
- **Architecture microservices** : Backend Flask + Frontend React + Base de données MySQL

## 🏗️ Architecture

```
rh/
├── backend/          # API Flask
│   ├── backend.py    # Serveur principal
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/         # Interface React
│   ├── src/
│   ├── package.json
│   └── Dockerfile
├── docker-compose.yml
└── README.md
```

## 🛠️ Technologies utilisées

### Backend
- **Flask** : Framework web Python
- **SQLAlchemy** : ORM pour MySQL
- **JWT** : Authentification sécurisée
- **EasyOCR** : Extraction de texte des images
- **PyMuPDF** : Traitement des PDF
- **Elasticsearch** : Moteur de recherche
- **Groq API** : Analyse intelligente des CV

### Frontend
- **React** : Interface utilisateur
- **Tailwind CSS** : Styling moderne
- **Axios** : Communication avec l'API

### Infrastructure
- **Docker** : Conteneurisation
- **MySQL** : Base de données
- **Elasticsearch** : Indexation et recherche

## 📋 Prérequis

- Docker et Docker Compose
- Node.js (pour le développement frontend)
- Python 3.8+ (pour le développement backend)

## 🚀 Installation et démarrage

### 1. Cloner le repository
```bash
git clone <votre-repo>
cd rh
```

### 2. Configuration des variables d'environnement
Créer un fichier `.env` à la racine du projet :
```bash
GROQ_API_KEY=votre_cle_api_groq
```

### 3. Démarrage avec Docker Compose
```bash
docker-compose up --build
```

L'application sera accessible sur :
- Frontend : http://localhost:3000
- Backend API : http://localhost:5000

## 🔧 Configuration

### Variables d'environnement

| Variable | Description | Défaut |
|----------|-------------|---------|
| `GROQ_API_KEY` | Clé API Groq pour l'analyse des CV | Requis |
| `DB_USER` | Utilisateur MySQL | hazem |
| `DB_PASSWORD` | Mot de passe MySQL | hazem |
| `DB_HOST` | Hôte MySQL | mysql |
| `DB_PORT` | Port MySQL | 3306 |
| `DB_NAME` | Nom de la base de données | users |

### Compte administrateur par défaut
- **Username** : admin
- **Password** : adminpass

⚠️ **Important** : Changez ces identifiants en production !

## 📖 Utilisation

### 1. Connexion
- Accédez à http://localhost:3000
- Connectez-vous avec les identifiants admin

### 2. Upload de CV
- Cliquez sur "Upload CV"
- Sélectionnez un fichier PDF
- Remplissez les informations requises (expérience, rôle, email)
- Le système analysera automatiquement le CV

### 3. Recherche de candidats
- Utilisez le formulaire de recherche
- Spécifiez les critères (rôle, expérience, compétences, etc.)
- Le système retournera les meilleurs candidats

## 🔍 Fonctionnalités détaillées

### Extraction OCR
- Support des fichiers PDF
- Extraction automatique du texte
- Traitement multi-pages

### Analyse intelligente
Le système extrait automatiquement :
- **Informations personnelles** : Nom complet
- **Expérience professionnelle** : Poste, entreprise, période, responsabilités
- **Stages** : Détails des stages effectués
- **Certifications** : Certificats avec émetteur et année
- **Formation** : Diplômes et institutions
- **Compétences** : Liste des compétences techniques

### Recherche sémantique
- Recherche par mots-clés
- Pondération intelligente des critères
- Scoring automatique des candidats
- Filtrage par expérience

## 🔒 Sécurité

- Authentification JWT
- Hachage des mots de passe avec bcrypt
- Variables d'environnement pour les secrets
- CORS configuré
- Validation des données

## 🐛 Développement

### Installation des dépendances

#### Backend
```bash
cd backend
pip install -r requirements.txt
```

#### Frontend
```bash
cd frontend
npm install
```

### Lancement en mode développement

#### Backend
```bash
cd backend
python backend.py
```

#### Frontend
```bash
cd frontend
npm start
```

## 📝 API Endpoints

### Authentification
- `POST /login` - Connexion utilisateur
- `POST /register` - Création d'utilisateur (admin uniquement)

### CV
- `POST /post` - Upload et analyse de CV
- `POST /search_cv` - Recherche de candidats

## 🤝 Contribution

1. Fork le projet
2. Créez une branche pour votre fonctionnalité
3. Committez vos changements
4. Poussez vers la branche
5. Ouvrez une Pull Request

## 📄 Licence

Ce projet est sous licence MIT.

## 🆘 Support

Pour toute question ou problème :
1. Vérifiez la documentation
2. Consultez les issues existantes
3. Créez une nouvelle issue si nécessaire

## 🔄 Mise à jour

Pour mettre à jour le projet :
```bash
git pull origin main
docker-compose down
docker-compose up --build
```

---

**Note** : Ce système est conçu pour automatiser le processus de sélection de candidats en utilisant l'IA pour analyser les CV et identifier les meilleurs profils selon vos critères.