# import sqlite3 as sql


# def createDB():
#     conn = sql.connect("testeo.db")
#     conn.commit
#     conn.close

# def createTable():
#     conn = sql.connect("testeo.db")
#     cursor = conn.cursor()
#     cursor.execute(
#         """CREATE TABLE users(
#         id integer,
#         name text,
#         username text,
#         email text,
#         pass text)"""
#     )
#     conn.commit
#     conn.close

# def insertRow(id, name, username, email, passw):
#     conn = sql.connect("testeo.db")
#     cursor = conn.cursor()
#     instruction = f"INSERT INTO users VALUES ({id}, '{name}', '{username}', '{email}', '{passw}')"
#     cursor.execute(instruction)
#     conn.commit()
#     conn.close()

# def readRows():
#     conn = sql.connect("testeo.db")
#     cursor = conn.cursor()
#     instruction = f"SELECT * FROM users"
#     cursor.execute(instruction)
#     datos = cursor.fetchall()
#     conn.commit()
#     conn.close()
#     print(datos)

# if __name__ == "__main__":
#     #createDB()
#     #createTable()
#     #insertRow(1234,"juanito", "juanito1234", "juanito123@gmail.com", "passw222")
#     #insertRow(1122,"santiago", "santiago1234", "santiago123@gmail.com", "passw222")
#     readRows()
#     print("hola que tal")