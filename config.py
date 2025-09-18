import mysql.connector as sql
import pwinput as pw


class CBT:
    __mycon = None 
    __mycursor = None

    def __init__(self,**kwargs):
        self.__mycon =sql.connect(
            host =kwargs.get('host','127.0.0.1'),
            port =kwargs.get('port','3306'),
            user =kwargs.get('user','root'),
            password = kwargs.get('password'),
            db = kwargs.get('db')
        )
        self.__mycon.autocommit = True
        self.__mycursor = self. __mycon.cursor()

    def fetchStudents(self):
        query = "SELECT * FROM users WHERE is_staff = 0 "
        self.__mycursor.execute(query)
        details = self.__mycursor.fetch()
        return details

    def register(self):
        user = {
            'name': input('Name: ').strip(),
            'email': input('Email: ').strip(),
            'password': input('password: ').strip(),
            'score': 0
        } 
        query = "INSERT INTO users(fullname,email,password) VALUES(%s,%s,%s)"
        values = (user['name'],user['email'],user['password'])
        self.__mycursor.execute(query,values)

        return 'Registration successful'

        
    def SignIn(self):
        email = input('Email: ').strip()
        password= pwinput()
        query ="SELECT * FROM users WHERE email =%s AND password =%s"
        values =(email,password)
        self.__mycursor.execute(query,values)
        details =self.__mycursor.fetchone()
        if details:
            return details 
        else:
            return None
    def addQuestions(self, staff_id):
        question= input ("Question: ")    

    def viewQuestions(self):
        query = "SELECT e.question,e.answer,e,mark,u.fullname, e.created_at FROM as e LEFT JOIN users as u ON e.created"



    # def staffSignin(self):
    