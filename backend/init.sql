-- Sélectionner la base de données (assurez-vous qu'elle est créée par docker-compose)
USE helloSql;

-- Création de la table 'users' si elle n'existe pas déjà
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

-- Insertion de quelques utilisateurs par défaut
INSERT INTO users (name) VALUES 
    ('Achraf'),
    ('Fatima'),
    ('Mehdi'),
    ('Nadia'),
    ('Yassine');

-- Vérification des données
SELECT * FROM users;
