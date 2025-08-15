import logging
from flask import Flask
from flask_jwt_extended import JWTManager, get_jwt, jwt_required, create_access_token, get_jwt_identity
from flask_sqlalchemy import SQLAlchemy
import os
import time
import socket
from flask_cors import CORS 
logging.basicConfig(level=logging.INFO) 
from flask import Flask, request, jsonify
from datetime import timedelta
from sqlalchemy.exc import SQLAlchemyError
import tempfile
import easyocr
import requests as pyrequests
import json as pyjson
import fitz
import json
from flask_bcrypt import Bcrypt
from elasticsearch import Elasticsearch


es = Elasticsearch("http://elasticsearch:9200")
app = Flask(__name__)
CORS(app, origins=["http://localhost:3000"])
# Connexion à MySQL via variables d’environnement
DB_USER = os.getenv("DB_USER", "hazem")
DB_PASSWORD = os.getenv("DB_PASSWORD", "hazem")
DB_HOST = os.getenv("DB_HOST", "mysql")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME", "users")

# Format : mysql+pymysql://user:password@host:port/dbname
app.config['SQLALCHEMY_DATABASE_URI'] = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'votre_cle_secrete'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=1)
db = SQLAlchemy(app)
jwt = JWTManager(app)
bcrypt = Bcrypt(app)

# Modèle User
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='user')


def wait_for_mysql(host, port):
    while True:
        try:
            socket.create_connection((host, int(port)), timeout=5)
            print(" MySQL est prêt.")
            break
        except OSError:
            print("En attente de MySQL...")
            time.sleep(2)



with app.app_context():
    wait_for_mysql(DB_HOST, DB_PORT)
    db.create_all()


# ajout de utulisateur


@app.route('/register', methods=['POST'])
@jwt_required()
def register():
    try:
        # Logging de la requête
        app.logger.info(f"\n{'='*50}\nNouvelle tentative d'enregistrement")
        # Récupération de l'utilisateur courant
        current_user = get_jwt_identity()
        claims = get_jwt() 
        app.logger.info(f"Utilisateur actuel: {current_user}")
        # Vérification des privilèges admin      
        data = request.get_json()
        if not data:
            app.logger.error("Aucune donnée JSON reçue")
            return jsonify({"msg": "Données manquantes"}), 400
            
        username = data.get('username')
        password = data.get('password')
        role = data.get('role', 'user').lower()  # Normalisation en minuscules
        app.logger.info(f"Tentative création utilisateur: {username} ({role})")
        
        # Validation des champs
        if not username or not password:
            app.logger.warning("Champs obligatoires manquants")
            return jsonify({
                "msg": "Nom d'utilisateur et mot de passe requis",
                "missing_fields": [
                    field for field in ['username', 'password'] 
                    if not data.get(field)
                ]
            }), 400
        
                # Vérification de l'unicité
        if User.query.filter_by(username=username).first():
            app.logger.warning(f"Nom d'utilisateur déjà utilisé: {username}")
            return jsonify({
                "msg": "Nom d'utilisateur indisponible"
            }), 409  

        # Création de l'utilisateur
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
        new_user = User(
            username=username,
            password=hashed_password,
            role=role,
        )
        
        db.session.add(new_user)
        db.session.commit()
        app.logger.info(f"Utilisateur créé avec succès: {username} (ID: {new_user.id})")

        return jsonify({
            "msg": "Utilisateur créé",
            "user": {
                "id": new_user.id,
                "username": new_user.username,
                "role": new_user.role,
            }
        }), 201
        
    except SQLAlchemyError as e:
        db.session.rollback()
        app.logger.error(f"Erreur base de données: {str(e)}", exc_info=True)
        return jsonify({
            "msg": "Erreur de base de données",
            "error": "database_error"
        }), 500
        
    except Exception as e:
        app.logger.error(f"Erreur inattendue: {str(e)}", exc_info=True)
        return jsonify({
            "msg": "Erreur interne du serveur",
            "error": "server_error"
        }), 500


#login et reception de jwttoken
@app.route('/login', methods=['POST'])
def login():
    try:
        app.logger.info(f"\n{'='*50}\nNouvelle tentative de login ")
        data = request.get_json()
        if not data:
            app.logger.error("Aucune donnée JSON reçue")
            return jsonify({"msg": "Données manquantes"}), 400

        username = data.get('username')
        password = data.get('password')
        app.logger.info(f"Tentative de connexion pour: {username}")
        if not username or not password:
            app.logger.warning("Champs manquants")
            return jsonify({"msg": "Nom d'utilisateur et mot de passe requis"}), 400

        # Recherche utilisateur
        user = User.query.filter_by(username=username).first()
        if not user:
            app.logger.warning(f"Utilisateur {username} non trouvé")
            return jsonify({"msg": "Identifiants invalides"}), 401

        # Vérification mot de passe
        if not bcrypt.check_password_hash(user.password, password):
            app.logger.warning("Mot de passe incorrect")
            return jsonify({"msg": "Identifiants invalides"}), 401

        
        access_token = create_access_token(
           identity=user.username,  # doit être une string
          additional_claims={"role": user.role
                             }  
           )
        app.logger.info(f"Connexion réussie pour {username}")

        # Réponse
        return jsonify({
            "token": access_token,
            "token_type": "bearer",
            "user": {
                "id": user.id,
                "username": user.username,
                "role": user.role
            }
        })

    except Exception as e:
        app.logger.error(f"ERREUR: {str(e)}", exc_info=True)
        return jsonify({
            "msg": "Erreur d'authentification",
            "error": str(e)
        }), 500


def create_admin_user():
    """Créer un utilisateur admin s'il n'existe pas déjà."""
    with app.app_context():
        admin_username = "admin"
        admin_password = "adminpass"  # 💡 Change ce mot de passe après le test
        existing_admin = User.query.filter_by(username=admin_username).first()

        if existing_admin:
            app.logger.info("Admin déjà présent.")
        else:
            hashed_password = bcrypt.generate_password_hash(admin_password).decode('utf-8')
            new_admin = User(username=admin_username, password=hashed_password, role="admin")
            db.session.add(new_admin)
            db.session.commit()
            app.logger.info(f"Admin '{admin_username}' créé avec succès.")


@app.route('/post', methods=['POST'])
@jwt_required()
def post_cv():
    # Vérifier la présence du fichier
    if 'file' not in request.files:
        return jsonify({'error': 'Aucun fichier reçu'}), 400
    file = request.files['file']
    experiance = request.form.get('experiance', '')
    mail = request.form.get('mail', '')
    experiance = int(experiance)
    role = request.form.get('role', '')

    # Sauvegarder temporairement le fichier
    with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp:
        file.save(tmp.name)
        pdf_path = tmp.name
    all_results = []
    try:
        doc = fitz.open(pdf_path)
        reader = easyocr.Reader(['en'], gpu=False)  
        for page_num in range(len(doc)):
            page = doc[page_num]
            # Sauvegarder chaque page en PNG temporaire
            with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as img_tmp:
                pix = page.get_pixmap(dpi=300)
                pix.save(img_tmp.name)
                # OCR sur l'image
                result = reader.readtext(img_tmp.name, detail=0)
                all_results.extend(result)
                os.remove(img_tmp.name)
        doc.close()
        os.remove(pdf_path)
        text = ' '.join(all_results)
        logging.info(f"Texte extrait: {text[:100]}...")  
    except Exception as e:
        os.remove(pdf_path)
        return jsonify({'error': f'OCR error: {str(e)}'}), 500



    # Appel à l'API Groq
    api_key = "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"
    url = "https://api.groq.com/openai/v1/chat/completions"
    prompt = f"""
Extract the following information from this resume text and return it as a JSON object with the following structure and without any explication just the json without even ```json:
- name (full name of the candidate)
- work_experience (list of experiences with job title, company, period, location, and responsibilities) 
- internships (list like work experience)
- certificates (list of certificate names with issuer and year if available)
- education (list of degrees/diplomas with institution and year)
- skills (list of key skills)

Resume text:
{text}

Respond only with valid JSON.
"""
    payload = {
        "model": "meta-llama/llama-4-scout-17b-16e-instruct",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    try:
        response = pyrequests.post(url, headers=headers, json=payload)
        if not response.ok:
            return jsonify({'error': f'Groq API error: {response.status_code} {response.text}'}), 500
        content = response.json()["choices"][0]["message"]["content"]
        # Parser le JSON
        try:
            parsed_result = pyjson.loads(content)
        except pyjson.JSONDecodeError:
            return jsonify({'error': 'Réponse Groq non JSON', 'raw': content}), 500
    except Exception as e:
        return jsonify({'error': f'Erreur appel Groq: {str(e)}'}), 500
    

    # Ajouter experiance et role dans le JSON
    parsed_result['experiance'] = experiance
    parsed_result['role'] = role
    parsed_result['email'] = mail
    try:
        es.index(
         index="postule",   
         document=parsed_result
        )
        app.logger.info(f"success")
    except Exception as e:
        app.logger.error(f"Erreur insertion Elasticsearch: {e}")
    return jsonify(parsed_result)


@jwt_required()
@app.route('/search_cv', methods=['POST'])
def search_cv():
    data = request.json

    # Récupérer les champs envoyés par le user
    role = data.get('role', '')
    work_experience = data.get('work_experience', '')
    internships = data.get('internships', '')
    certificates = data.get('certificates', '')
    education = data.get('education', '')
    skills = data.get('skills', '')
    experiance = int(data.get('experiance', 0))  # numérique

    # Construction de la requête avec scoring pondéré
    query = {
        "bool": {
            "should": [],
            "minimum_should_match": 1  # au moins un champ doit matcher
        }
    }

    # Pondérations : plus le boost est élevé, plus ça influence le score final
    if role:
        query['bool']['should'].append({
            "match": {"role": {"query": role, "boost": 1.5}}
        })
    if work_experience:
        query['bool']['should'].append({
            "match": {"work_experience": {"query": work_experience, "boost": 2}}
        })
    if internships:
        query['bool']['should'].append({
            "match": {"internships": {"query": internships, "boost": 1}}
        })
    if certificates:
        query['bool']['should'].append({
            "match": {"certificates": {"query": certificates, "boost": 0.5}}
        })
    if education:
        query['bool']['should'].append({
            "match": {"education": {"query": education, "boost": 1.2}}
        })
    if skills:
        query['bool']['should'].append({
            "match": {"skills": {"query": skills, "boost": 1.1}}
        })

    # Expérience : on peut la traiter comme un filtre + booster
    if experiance:
        query['bool']['should'].append({
            "range": {"experiance": {"gte": experiance, "boost": 1}}
        })

    # Requête ES
    results = es.search(
        index="postule",
        query=query,
        _source=["email", "role", "skills", "education", "certificates", "work_experience", "internships", "experiance"],
        size=3
    )

    hits = results['hits']['hits']

    # Retourner résultats avec le score pour debug
    return jsonify([
        {
            **hit['_source'],
            "score": hit['_score']
        }
        for hit in hits
    ])






if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)