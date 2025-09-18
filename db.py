import mysql.connector as sql

mycon = sql.connect(
  host ='127.0.0.1',
  port =3306,
  user ="root",
  db = "charles_db"
)
mycon.autocommit = True
mycursor = mycon.cursor()

# mycursor.execute("DROP DATABASE charles'_db")
# for db in mycursor:
#   print(db)



# 1. Creating a Database
# mycursor.execute("CREATE DATABASE charles_db")
# 2. creating a table
# mycursor.execute("""
#     CREATE TABLE users(
#     id INT PRIMARY KEY AUTO_INCREMENT,
#     fullname VARCHAR(50),
#     email VARCHAR(50) UNIQUE,
#     password VARCHAR(50),
#     is_staff BOOL DEFAULT FALSE,
#     date_created DATETIME DEFAULT CURRENT_TIMESTAMP
            
#           )
#       """)

# mycursor.execute("ALTER TABLE users CHANGE fullname full_name VARCHAR(50)")
# mycusor.execute("ALTER TABLE users DROP COLUMN fullname")
# mycursor.execute("ALTER TABLE users ADD COLUMN fullname VARCHAR(50) AFTER id")

# mycursor.execute("DROP TABLE users")


# mycursor.execute("INSERT INTO users(full_name,email,password,is_staff) VALUES('Bernard Fagg', 'fagg@gmail.com', 'BernFag7', '0')")

# import pwinput as pw
# def reg():
#   name = input("fullname: ")
#   email = input('Email: ')
#   password = pw.pwinput()

#   query = "INSERT INTO users(fullname, email, password) VALUES (%s,%s,%s)"
#   values = (name,email,password)
#   mycursor.execute(query,values)
#   print('Reg successful')
# reg() #so far you didn't call the function, then it wont run on your terminal


# query ="UPDATE users SET is_staff = 1"
# query = "UPDATE users SET is_staff = 1 WHERE id = 1"
# mycursor.execute(query)

# query = "DELETE FROM users WHERE id = 1"
# mycursor.execute(query)
# print('account deleted successfully')



# DQl QUERIES
# query = "SELECT * FROM users"
# query = "SELECT email FROM users"
# query = "SELECT email, password FROM users WHERE id = 2"
# query = "SELECT email, password FROM users WHERE fullname LIKE '%a%' "
# mycursor.execute(query)
# details = mycursor.fetchall()
#details = mycursor.fetchone
# print(details)
# def getme(name, *arg,**kwargs):
#   print(name)
#   print(arg)
#   print(kwargs)

# getme('charles','paul','mahmud','dami','ope', height= 35, width=10)

# mycursor.execute('''
#     CREATE TABLE exams(
#     id INT PRIMARY KEY AUTO_INCREMENT,
#     question TEXT,
#     answer VARCHAR(50),
#     mark FLOAT,
#     created_by INT,
#     created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
#     FOREIGN KEY REFERENCES (created_by) users(id) ON DELETE CASCADE   
#     )
#   ''')


# query = "INSERT INTO exams(question, answer, mark, created_by) VALUES(%s, %s, %s, %s)"

# question1 = "What is your name?"
# answer1 = "Ayo Ade"
# mark = 5
# created_by = 1

# mycursor.execute(query, (question1, answer1, mark, created_by))

query = "INSERT INTO exams (question, answer, mark , created_by ) VALUES(%s, %s, %s, %s)"
question2 = "Who is the current president of Nigeria ?"
answer2 = "President Bola Ahmed Tinubu"
mark = 5.8
created_by = 1

mycursor.execute(query, (question2, answer2, mark, created_by))