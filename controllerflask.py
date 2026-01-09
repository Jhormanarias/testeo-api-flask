import sqlite3 as sql
from flask import Flask, jsonify, request

app = Flask(__name__)
@app.route('/users', methods=['GET'])
def get_users():
    conn = sql.connect("testeo.db")
    cursor = conn.cursor()
    instruction = "SELECT * FROM users"
    cursor.execute(instruction)
    datos = cursor.fetchall()
    conn.close()
    users = []
    for row in datos:
        user = {
            "id": row[0],
            "name": row[1],
            "username": row[2],
            "email": row[3],
            "pass": row[4]
        }
        users.append(user)
    return jsonify(users)

@app.route('/users', methods=['POST'])
def add_user():
    new_user = request.get_json()
    conn = sql.connect("testeo.db")
    cursor = conn.cursor()
    instruction = f"INSERT INTO users VALUES ({new_user['id']}, '{new_user['name']}', '{new_user['username']}', '{new_user['email']}', '{new_user['pass']}')"
    cursor.execute(instruction)
    conn.commit()
    conn.close()
    return jsonify({"message": "User added successfully"}), 201

if __name__ == "__main__":
    app.run(debug=True)
    print("hola que tal")