from flask import Flask, jsonify, request
import mysql.connector

app = Flask(__name__)

# Connect to MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="newpassword",
    database="casl_db"
)

cursor = db.cursor(dictionary=True)

@app.route('/')
def home():
    return jsonify({"message": "CASL backend is running!"})


@app.route('/players', methods=['POST'])
def add_player():
    data = request.get_json()
    name = data['name']
    country = data['country']
    role = data['role']

    query = "INSERT INTO Player (name, country, role) VALUES (%s, %s, %s)"
    cursor.execute(query, (name, country, role))
    db.commit()

    return jsonify({"message": "Player added successfully"}), 201


@app.route('/players', methods=['GET'])
def get_players():
    cursor.execute("SELECT * FROM Player")
    players = cursor.fetchall()
    return jsonify(players)

@app.route('/players/<int:player_id>', methods=['GET'])
def get_player(player_id):
    cursor.execute("SELECT * FROM Player WHERE player_id = %s", (player_id,))
    player = cursor.fetchone()
    if player:
        return jsonify(player)
    else:
        return jsonify({"message": "Player not found"}), 404
    
@app.route('/players/<int:player_id>', methods=['PUT'])
def update_player(player_id):
    data = request.get_json()
    name = data.get('name')
    country = data.get('country')
    role = data.get('role')

    query = "UPDATE Player SET name=%s, country=%s, role=%s WHERE player_id=%s"
    cursor.execute(query, (name, country, role, player_id))
    db.commit()

    return jsonify({"message": "Player updated successfully"})

@app.route('/players/<int:player_id>', methods=['DELETE'])
def delete_player(player_id):
    cursor.execute("DELETE FROM Player WHERE player_id = %s", (player_id,))
    db.commit()
    return jsonify({"message": "Player deleted successfully"})

if __name__ == '__main__':
    app.run(debug=True)