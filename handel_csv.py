import csv
import mysql.connector

params = []
query = ''
with open('sample.csv','r',encoding='utf8') as f:
    reader = csv.reader(f)
    columns = next(reader)
    print(", ".join(columns))
    query = f"INSERT INTO table1({", ".join(columns)}) VALUES ({", ".join(['%s' for _ in columns])})"
    print(query)

    for row in reader:
        params.append(tuple(row))

print(query)
print(params)

cnx = mysql.connector.connect(
    host = "localhost",
    user = "root",
    db = "testdb",
    use_pure = True

)

cursor = cnx.cursor()
cursor.execute('create table table1 (id int primary key auto_increment,name varchar(100),age int, city varchar(100))')
cursor.executemany(query,params)
cnx.commit()