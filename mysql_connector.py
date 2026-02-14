import mysql.connector
from mysql.connector import connect

mydb=mysql.connector.connect(host="localhost",user="root",passwd="Prateek@#/123",database="student_data")

mycursor = mydb.cursor()
# mycursor.execute("show databases")
# all databases would be stored in cursor

# for i in mycursor:
#    print(i)


#mycursor.execute("show tables")

# for i in mycursor:
#     print(i)

mycursor.execute("select * from student")
# for i in mycursor:
#     print(i)


# another method for fetching data
# storing in a variable
# result=mycursor.fetchall()
#
# for i in result:
#     print(i)

#for getting one result
result=mycursor.fetchone()

print(result)


# executemany()
# Used for inserting multiple rows
# data = [
#     (1, "Prateek"),
#     (2, "Rahul")
# ]
#
# mycursor.executemany("INSERT INTO student VALUES(%s,%s)", data)
# mydb.commit()
#
# 6️⃣ commit() (Very Important)
# Used after:
#
# INSERT
# UPDATE
# DELETE
# mydb.commit()
# Without commit → data not saved.
#

# fetchmany(size)
# Returns limited number of rows
# rows = mycursor.fetchmany(2)
# print(rows)
#  Gets 2 rows only.


# rowcount
# Tells how many rows affected.
# print(mycursor.rowcount)