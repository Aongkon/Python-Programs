import mysql.connector

db_name = 'python_test_db'

mydbconnection = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    passwd = 'root',
    database = db_name
) ## eta ekta database connection
# print(mydbconnection)



mycursor = mydbconnection.cursor()

# sqlquery = "CREATE DATABASE " + db_name

sqlquery = """ 
                CREATE TABLE Student(
                ROLL VARCHAR(4),
                NAME VARCHAR(50)
                )
           """

mycursor.execute(sqlquery)
print("create table successful")