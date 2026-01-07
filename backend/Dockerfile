# Utilisation de l'image officielle de Python 3.11 (stable)
FROM python:3.11

# Définir le répertoire de travail dans le conteneur
WORKDIR /app

# Copier le fichier des dépendances avant le reste du code
COPY requirements.txt .

# Installer les dépendances
RUN pip install --no-cache-dir -r requirements.txt

# Copier tout le code de l'application dans le conteneur
COPY . .

# Exposer le port 5000 (utilisé par Flask)
EXPOSE 5000

# Définir la variable d'environnement pour désactiver le cache Python
ENV PYTHONUNBUFFERED=1

# Lancer l'application Flask
CMD ["python", "connexionBD.py"]
