import psycopg2

def createtable():
    conn = psycopg2.connect("dbname = 'data2' user='postgres' password='Postgres' port ='5432' host='localhost' " )
    cur = conn.cursor()

    cur.execute("CREATE TABLE data(rollno INTEGER, name TEXT, marks REAL)  ")

    conn.commit()
    conn.close()


def insert(roll,name,mark):
    conn = psycopg2.connect("dbname='data2' user='postgres' password='Postgres' port='5432' host='localhost' ")
    cur = conn.cursor()
    cur.execute("INSERT INTO data VALUES(%s,%s,%s)" ,(roll ,name,mark))
    conn.commit()
    conn.close()

def view():
    conn = psycopg2.connect("dbname='data2' user='postgres' password='Postgres' port='5432' host='localhost' ")
    cur = conn.cursor()
    cur.execute("SELECT *FROM data")
    row = cur.fetchall()
    conn.commit()
    conn.close()
    return row

def delete(roll):
    conn = psycopg2.connect("dbname='data2' user='postgres' password='Postgres' port='5432' host='localhost'")
    cur = conn.cursor()
    cur.execute("DELETE FROM data WHERE rollno=%s",(roll,))
    conn.commit()
    conn.close()

def update(nam,mark,roll):
    conn = psycopg2.connect("dbname ='data2' user='postgres' password='Postgres' port='5432' host='localhost'")
    cur = conn.cursor()
    cur.execute("UPDATE data SET name=%s , marks=%s WHERE rollno=%s",(nam,mark,roll))
    conn.commit()
    conn.close()

print(view())
update('super',22,1)
print(view())