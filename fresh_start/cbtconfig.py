import mysql.connector as sql
import pwinput as pw



class CBT:
  __mycon = None 
  __mycursor = None

  def __init__(self,**collect):
    try:
      self.__mycon = sql.connect(
            host = collect.get('host', '127.0.0.1'),
            port = collect.get('port','3306'),
            user = collect.get('user','root'),
            password = collect.get('password',''),#there is no default password currently for mysql but then lets set it to an empty string
            db = collect.get('db','freshstart')     
      )
      self.__mycon.autocommit = True
      self.__mycursor = self.__mycon.cursor()
    except Exception as e:
      print(f'errror during database connection:{e}')
  
  def register_user(self,username,password,email,is_staff =0):
    try:
      query = "INSERT INTO users(username,password,email,is_staff) VALUES(%s,%s,%s,%s)"
      self.__mycursor.execute(query,(username,password,email,is_staff))
      return "Registration Successful !"
    except Exception as e:
      return f"Error During user Registration: {e}"
  def sign_in(self,email,password):
    try:
      query ="SELECT* FROM users WHERE  email=%s AND password = %s "
      values =(email,password)
      self.__mycursor.execute(query,values) 
      user_details = self.__mycursor.fetchone()
      return user_details
    except Exception as e:
      print(f" An Error came up during sign-in:{e}")
      return None
  def add_question(self,question_and_Option,answer,user_id):
    try:
      query ="INSERT INTO questions(user_id,question_and_Option,answer) VALUES(%s,%s,%s)"
      self.__mycursor.execute(query,(user_id,question_and_Option,answer))
      return 'Question added succesfully'
    
    except Exception as e:
      print(f'An error came up during addition of question{e}')
  


  def update_question(self, question_id, new_question_and_Option, new_answer):
    try:
        query = "UPDATE questions SET question_and_Option = %s, answer = %s WHERE id = %s"
        self.__mycursor.execute(query, (new_question_and_Option, new_answer, question_id))
        return "Question updated successfully"
    except Exception as e:
        return f'An error came up during question update: {e}'    

  
  def delete_question(self, question_id):
    try:
        query = "DELETE FROM questions WHERE id = %s"
        self.__mycursor.execute(query, (question_id,))
        return "Question deleted successfully"
    except Exception as e:
        return f'An error came up during question deletion: {e}'

  def view_all_users_with_scores(self):
    try:
        query = "SELECT username, score FROM users WHERE is_staff = 0"
        self.__mycursor.execute(query)

        all_users = self.__mycursor.fetchall()
        return all_users
    except Exception as e:
        return f'An error occurred while retrieving user scores: {e}'  
    
  def get_all_questions(self):
        try:
            query = "SELECT id,user_id,question_and_Option,answer FROM questions"
            self.__mycursor.execute(query)
            all_questions = self.__mycursor.fetchall()
            return all_questions
        except Exception as e:
            return f'An error occurred while retrieving questions: {e}'  

  def get_all_users(self):
        try:
            query = "SELECT * FROM users"
            self.__mycursor.execute(query)
            all_users = self.__mycursor.fetchall()
            return all_users
        except Exception as e:
            return f'An error occurred while retrieving users: {e}'  

  def make_user_staff(self, user_id):
        try:
            query = "UPDATE users SET is_staff = 1 WHERE id = %s"
            self.__mycursor.execute(query, (user_id,))
            return "User role updated to Staff successfully."
        except Exception as e:
            return f'An error occurred while updating the user role: {e}'  

  def get_user_score(self, user_id):
        try:
            query = "SELECT score FROM users WHERE id = %s"
            self.__mycursor.execute(query, (user_id,))
            user_score = self.__mycursor.fetchone()
            if user_score:
                return user_score[0]
            else:
                return None
        except Exception as e:
            return f'An error occurred while retrieving your score: {e}'              


  # def update_user_score(self,user_id,score):
  #     try:
  #         query= "UPDATE users SET score =%s where id=%s"
  #         self.__mycursor.execute(query, (user_id,score))
          

              




