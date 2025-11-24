import mysql.connector

cnx = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    database = 'classicmodels',
    use_pure = True
)

momo = cnx.cursor()
momo.execute('USE classicmodels;')
momo.execute('SELECT * FROM orders LIMIT 1')
rows = momo.fetchone()
print(rows)

momo.execute("CREATE DATABASE IF NOT EXISTS names;")
momo.execute("USE names;")
momo.execute("CREATE TABLE IF NOT EXISTS users(" \
"id INT PRIMARY KEY auto_increment," \
"username VARCHAR(100) NOT NULL);")


username = input("Pleas enter your name: ")
momo.execute("INSERT INTO users (username) VALUES (%s)", (username,))
cnx.commit()



momo.close()
cnx.close()

# def greet(name):
    # return f"Hello {name}"