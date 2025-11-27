# pip install psycopg2 --------> me library eka haraha thmi python saha postgres athara sambandhathavaya hadanne

import psycopg2

HOST = "localhost"
DBNAME = "sqldemo"
USER = "postgres"
PASSWORD = "vikash"
PORT = "5433"

# query = "CREATE TABLE IF NOT EXISTS users (name VARCHAR(20), age INT);"
# query = " INSERT INTO users VALUES ('kamal',20), ('saman', 25) ('sunil',30);"
# query = "SELECT * FROM users;"
# query = "SELECT * FROM users WHERE age>22;"
# query = "DROP TABLE users;"


try:
    connection = psycopg2.connect(
        host=HOST, dbname=DBNAME, user=USER, password=PASSWORD, port=PORT)
    cursor = connection.cursor()
    cursor.execute(query)
    result = cursor.fetchall()#Data okkoma ganna fetchall method eka use krnv
    print(result)
    connection.commit()

except :
    print("something went wrong")
finally:
    cursor.close()
    connection.close()     