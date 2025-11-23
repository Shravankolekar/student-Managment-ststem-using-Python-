import mysql.connector

conn = mysql.connector.connect(
    host='localhost',       
    user='root',
    password='shravan',
    database='s1')
cur=conn.cursor()
s="create table studant12(id int  AUTO_INCREMENT PRIMARY KEY,name varchar(20),collagename varchar(40))"
cur.execute(s)
