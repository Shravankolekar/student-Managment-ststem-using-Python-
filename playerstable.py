import mysql.connector

m=mysql.connector.connect(host="localhost",
                          user="root",
                          password="shravan",
                          database="s1")
mc=m.cursor()
s="create table player1 (id int primary key AUTO_INCREMENT,name varchar(30),playingIn varchar(30),classs varchar(30),year int(4))"
mc.execute(s)

