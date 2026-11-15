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
                INSERT INTO STUDENT(ROLL, NAME)
                VALUES('101', 'AONGKON')
           """

mycursor.execute(sqlquery)
mydbconnection.commit()
print("Student inserted successfully")