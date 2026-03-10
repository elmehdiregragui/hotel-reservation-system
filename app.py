from flask import Flask, render_template, request, redirect, url_for
import pandas as pd
import matplotlib.pyplot as plt
import sqlite3

app = Flask(__name__)

# Page d'accueil
@app.route('/')
def home():
    return render_template('accueil.html')

# Page de connexion
@app.route('/connexion', methods=['GET', 'POST'])
def connexion():
    if request.method == 'POST':
        email = request.form.get('email')
        mot_de_passe = request.form.get('mot_de_passe')

        if email == "utilisateur@exemple.com" and mot_de_passe == "motdepasse123":
            return redirect(url_for('affichage'))
        else:
            return render_template('connexion.html', error="Identifiants incorrects")
    return render_template('connexion.html')

# Page d'inscription
@app.route('/inscription', methods=['GET', 'POST'])
def inscription():
    if request.method == 'POST':
        nom = request.form.get('nom')
        prenom = request.form.get('prenom')
        email = request.form.get('email')
        mot_de_passe = request.form.get('mot_de_passe')
        return redirect(url_for('connexion'))
    return render_template('inscription.html')

# Route d'affichage des hôtels
@app.route('/affichage')
def affichage():
    # Affiche la liste des hôtels
    return render_template('affichage.html')

# Route pour les détails de l'hôtel 1 (Ritz)
@app.route('/detail1')
def hotel_detail_1():
    return render_template('detail1.html')

# Route pour les détails de l'hôtel 2 (Palazzo Avino)
@app.route('/detail2')
def hotel_detail_2():
    return render_template('detail2.html')

# Route pour les détails de l'hôtel 3 (Mamounia)
@app.route('/detail3')
def hotel_detail_3():
    return render_template('detail3.html')

# Route pour les détails de l'hôtel 4 (Royal)
@app.route('/detail4')
def hotel_detail_4():
    return render_template('detail4.html')

# Routes pour les réservations des hôtels

# Réservation pour Hôtel Ritz
@app.route('/reservation1', methods=['GET', 'POST'])
def reservation1():
    if request.method == 'POST':
        # Récupérer les informations de réservation
        nom = request.form['nom']
        email = request.form['email']
        date_arrivee = request.form['date_arrivee']
        date_depart = request.form['date_depart']
        nb_personnes = request.form['nb_personnes']

        # Après la réservation, s'ouvre la page de confirmation
        return redirect(url_for('confirmation1'))
    return render_template('reservation1.html')

# Confirmation de la réservation pour Hôtel Ritz
@app.route('/confirmation1')
def confirmation1():
    return render_template('confirmation1.html')

# Réservation pour Hôtel Palazzo Avino
@app.route('/reservation2', methods=['GET', 'POST'])
def reservation2():
    if request.method == 'POST':
        nom = request.form['nom']
        email = request.form['email']
        date_arrivee = request.form['date_arrivee']
        date_depart = request.form['date_depart']
        nb_personnes = request.form['nb_personnes']
        return redirect(url_for('confirmation2'))
    return render_template('reservation2.html')

# Confirmation de la réservation pour Hôtel Palazzo Avino
@app.route('/confirmation2')
def confirmation2():
    return render_template('confirmation2.html')

# Réservation pour Hôtel Mamounia
@app.route('/reservation3', methods=['GET', 'POST'])
def reservation3():
    if request.method == 'POST':
        nom = request.form['nom']
        email = request.form['email']
        date_arrivee = request.form['date_arrivee']
        date_depart = request.form['date_depart']
        nb_personnes = request.form['nb_personnes']
        return redirect(url_for('confirmation3')) 
    return render_template('reservation3.html')

# Confirmation de la réservation pour Hôtel Mamounia
@app.route('/confirmation3')
def confirmation3():
    return render_template('confirmation3.html')

# Réservation pour Hôtel Royal
@app.route('/reservation4', methods=['GET', 'POST'])
def reservation4():
    if request.method == 'POST':
        nom = request.form['nom']
        email = request.form['email']
        date_arrivee = request.form['date_arrivee']
        date_depart = request.form['date_depart']
        nb_personnes = request.form['nb_personnes']
        return redirect(url_for('confirmation4'))
    return render_template('reservation4.html')

# Confirmation de la réservation pour Hôtel Royal
@app.route('/confirmation4')
def confirmation4():
    return render_template('confirmation4.html')

# Route pour afficher le graphique des réservations par hôtel
@app.route('/graphique_reservations')
def graphique_reservations():
    # Connexion à la base de données
    conn = sqlite3.connect("systemereservation.db")
    cursor = conn.cursor()

    # Récupérer le nombre de réservations par hôtel
    cursor.execute('''
        SELECT hotel.nom, COUNT(reservations.id)
        FROM hotel
        LEFT JOIN chambre ON hotel.idhotel = chambre.idhotel
        LEFT JOIN reservations ON chambre.idchambre = reservations.id_chambre
        GROUP BY hotel.nom
    ''')
    data = cursor.fetchall()

    # Fermer la connexion à la base de données
    conn.close()

    #  Les données pour le graphe
    hotel_names = [row[0] for row in data] 
    reservation_counts = [row[1] for row in data]

    # Création du graphe
    plt.figure(figsize=(10, 6))
    plt.bar(hotel_names, reservation_counts, color='skyblue')
    plt.xlabel('Hôtels')
    plt.ylabel('Nombre de réservations')
    plt.title('Répartition des réservations par hôtel')
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.savefig('static/graphereservation.png')
    plt.close()

    # Afficher le graphe dans la page HTML
    return render_template('graphereservation.html')

# Route pour afficher le graphique des tarifs par hôtel
@app.route('/graphetarif')
def graphique_tarifs():
    # Connexion à la base de données
    conn = sqlite3.connect("systemereservation.db")
    cursor = conn.cursor()

    # Récupérer les tarifs des hôtels
    cursor.execute('SELECT nom, tarif FROM hotel')
    data = cursor.fetchall()

    # Fermer la connexion à la base de données
    conn.close()

    hotel_names = [row[0] for row in data]
    hotel_prices = [row[1] for row in data] 

    # Création du graphe
    plt.figure(figsize=(10, 6))
    plt.bar(hotel_names, hotel_prices, color='green')
    plt.xlabel('Hôtels')
    plt.ylabel('Tarif ($/nuit)')
    plt.title('Répartition des tarifs par hôtel')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('static/graphetarif.png')
    plt.close()

    return render_template('graphetarif.html')

if __name__ == '__main__':
    app.run(debug=True)
