import sqlite3

# Connexion à la base de données
conn = sqlite3.connect("systemereservation.db")
cursor = conn.cursor()

# Classe Utilisateur
class Utilisateur:
    def __init__(self, nom, prenom, email, mot_de_passe):
        self.nom = nom
        self.prenom = prenom
        self.email = email
        self.mot_de_passe = mot_de_passe

    def __str__(self):
        return f"Utilisateur {self.nom} {self.prenom} ({self.email})"

    def inscription(nom, prenom, email, mot_de_passe):
        cursor.execute("SELECT * FROM utilisateurs WHERE email = ?", (email,))
        if cursor.fetchall():
            print("Email déjà utilisé. Veuillez essayer avec un autre.")
        else:
            cursor.execute("INSERT INTO utilisateurs (nom, prenom, email, mot_de_passe) VALUES (?, ?, ?, ?)", 
                           (nom, prenom, email, mot_de_passe))
            conn.commit()
            print("Inscription réussie!")

    def connexion(email, mot_de_passe):
        cursor.execute("SELECT * FROM utilisateurs WHERE email = ? AND mot_de_passe = ?", (email, mot_de_passe))
        utilisateur = cursor.fetchone()
        if utilisateur:
            return Utilisateur(*utilisateur)
        else:
            print("Email ou mot de passe incorrect.")
            return None

# Classe Hotel
class Hotel:
    def __init__(self, nom, adresse, tarif):
        self.nom = nom
        self.adresse = adresse
        self.tarif = tarif

    def __str__(self):
        return f"Hotel {self.nom}, {self.adresse}, {self.tarif}$ par nuit"

    def afficher_details_hotel(idhotel):
        cursor.execute("SELECT * FROM hotel WHERE idhotel = ?", (idhotel,))
        hotel = cursor.fetchone()
        if hotel:
            print(f"Nom de l'hôtel : {hotel[1]}")
            print(f"Adresse : {hotel[2]}")
            print(f"Tarif : {hotel[3]}$ par nuit")
        
        hotels = cursor.fetchall()
        return [Hotel(*hotel) for hotel in hotels]

# Classe Chambre
class Chambre:
    def __init__(self, idhotel, type_chambre):
        self.idhotel = idhotel
        self.type_chambre = type_chambre

    def __str__(self):
        return f"Chambre {self.type_chambre})"

    def afficher_chambres(idhotel):
        cursor.execute("SELECT * FROM chambre WHERE idhotel = ?", (idhotel,))
        chambres = cursor.fetchall()
        return [Chambre(*chambre) for chambre in chambres]

# Classe Reservation
class Reservation:
    def __init__(self, id, id_utilisateur, id_chambre, datearrivee, datedepart):
        self.id_utilisateur = id_utilisateur
        self.id_chambre = id_chambre
        self.datearrivee = datearrivee
        self.datedepart = datedepart
    def __str__(self):
        return f"Réservation {self.id} de {self.datearrivee} à {self.datedepart}, Statut: {self.statut}"

    def faire_reservation(id_utilisateur, id_chambre, datearrivee, datedepart):
        cursor.execute("SELECT disponibilite FROM chambre WHERE idchambre = ?", (id_chambre,))
        chambre = cursor.fetchone()

    def consulter_reservations(id_utilisateur):
        cursor.execute("SELECT * FROM reservations WHERE id_utilisateur = ?", (id_utilisateur,))
        reservations = cursor.fetchall()
        return [Reservation(*reservation) for reservation in reservations]

# Exemple d'utilisation

# Inscrire un utilisateur
Utilisateur.inscription("Maya", "Baich", "maya@example.com", "motdepasse")

# Connexion d'un utilisateur
utilisateur = Utilisateur.connexion("maya@example.com", "motdepasse")
if utilisateur:
    print(f"Utilisateur connecté: {utilisateur}")

# Afficher un hôtel
hotels = Hotel.rechercher_hotels(adresse="Paris")
for hotel in hotels:
    print(hotel)
