import mysql.connector

m=mysql.connector.connect(host="localhost",
                          user="root",
                          password="shravan",
                          database="s1")
mc=m.cursor()
s="create table bookrecoard1(id int primary key AUTO_INCREMENT,name varchar(30),bookname varchar(30),date DATE)"
mc.execute(s)
