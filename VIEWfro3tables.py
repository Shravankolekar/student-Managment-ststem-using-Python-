import mysql.connector

m=mysql.connector.connect(host="localhost",
                          user="root",
                          password="shravan",
                          database="s1")
mc=m.cursor()
s="create view GDMS as s.id,s.name,s.collagename,b.bookname,b,date,p.payingin,p.classs,p.year from studant12 s join bookrecoard1 b ON s.name = b.name join player1 p ON c.name = p.name"
mc.execute(s)
