from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import mysql.connector
import os

app = Flask(__name__)
CORS(app)

# Récupération des paramètres de connexion depuis les variables d'environnement
config = {
    "host": os.environ["MYSQL_HOST"], 
    "user": os.environ["MYSQL_USER"],  
    "password": os.environ["MYSQL_PASSWORD"],  
    "database": os.environ["MYSQL_DB"],  
    "port": int(os.environ["MYSQL_PORT"])
}

# Fonction pour établir une connexion MySQL avec gestion d'erreurs
def get_connection():
    try:
        return mysql.connector.connect(**config)
    except mysql.connector.Error as err:
        print(f"Erreur de connexion à MySQL : {err}")
        return None

# Fonction pour récupérer tous les utilisateurs
def get_users():
    """ Récupère tous les utilisateurs de la base de données """
    conn = get_connection()
    if conn is None:
        return []

    try:
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM users")
        users = [row[0] for row in cursor.fetchall()]
        return users
    except mysql.connector.Error as e:
        print(f"Erreur lors de la récupération des utilisateurs : {e}")
        return []
    finally:
        conn.close()

# Fonction pour vérifier si un nom est dans la base de données
def check_name_in_db(name):
    """ Vérifie si le nom existe dans la base de données """
    conn = get_connection()
    if conn is None:
        return None

    try:
        cursor = conn.cursor()
        
        # Debug : afficher le nom cherché
        print(f"Recherche du nom : {name}")
        
        cursor.execute("SELECT name FROM users WHERE name = %s", (name,))
        result = cursor.fetchone()
        
        # Debug : afficher le résultat
        print(f"Résultat trouvé : {result}")

        return result[0] if result else None
    except mysql.connector.Error as e:
        print(f"Erreur MySQL : {e}")
        return None
    finally:
        conn.close()

# API pour vérifier un nom (GET et POST)
@app.route('/api/check_name', methods=['GET', 'POST'])
def check_name():
    if request.method == 'POST':
        data = request.json
        name = data.get('name')
    else:
        name = request.args.get('name')

    if not name:
        return jsonify({"error": "Veuillez fournir un nom"}), 400

    found_name = check_name_in_db(name)

    if found_name:
        return jsonify({"message": f"Bonjour {found_name} !", "authorized": True})
    else:
        return jsonify({"message": "Vous n'avez pas le droit.", "authorized": False})
    
# API pour récupérer tous les utilisateurs (seulement si autorisé)
@app.route('/api/users', methods=['GET'])
def get_all_users():
    user = request.args.get('name')
    
    if not user or not check_name_in_db(user):
        return jsonify({"error": "Accès refusé"}), 403

    users = get_users()
    return jsonify({"users": users})

# Page d'accueil
@app.route('/')
def home():
    return render_template('index.html')  # Affiche index.html

# API Debug : Liste tous les utilisateurs (sans restriction)
@app.route('/api/debug_users', methods=['GET'])
def debug_users():
    users = get_users()
    return jsonify({"users": users})

# Lancer l'application Flask
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)  # Expose sur toutes les interfaces
