import mysql.connector

c= mysql.connector.connect(
    host='localhost',       
    user='root',
    password='shravan',
    database='s1')
cur=c.cursor()
s="CREATE VIEW studantbook AS SELECT s.id, s.name, s.collagename, c.bookname, c.date FROM shravan s JOIN bookrecoard c ON s.id = c.id;"
cur.execute(s)
