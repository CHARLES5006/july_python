from cbtconfig import CBT as CBT
import pwinput as pw  


class MyCBT(CBT):
  def __init__(self, **collect):
    try:
      super().__init__(host="localhost",user="root",password='',db='freshstart')
    except Exception as e:
      print(f"Failed to connect to database {e}")  

  def home(self):
    try:
      print('''
      Welcome to SMASH-it CBT APP
            1. Register
            2. Sign in
            3. Exit
      ''')    
      user = int(input("Enter your Choice: ").strip())
      if user == 1:
        self.register_user()
      elif user == 2:
        self.sign_in_user()
      elif user == 3:
        print('exiting, goodbye')
        exit()
      else:
        print("invalid choice... please enter a number between 1 and 3")
        self.home()


    except ValueError:
      print("Invalid input. Please enter a number between 1 and 3")
      self.home()

    except Exception as e:
      print(f"An unexpected error occured: {e}")  

  def register_user(self):
    try:
        print("Please enter your details to register...")
        username = input("Enter Fullname: ")
        email = input('Enter email:')
        password = pw.pwinput("Enter password: ",mask='*')
        is_staff = 0
            
        result = super().register_user(username,password,email,is_staff)
        print(result)
        self.home()
    except ValueError:
      print("Invalid Input.please enter a number...")
      self.home() 
    except Exception as e:
      print(f'An unexpected error occured: {e}')  

  def sign_in_user(self):
    try:
      print('please enter your details to sign in: ')
      
      email = input("enter email: ")
      password = pw.pwinput("enter password: ", mask ='+')
      self.user_details = super().sign_in(email, password)
      if self.user_details: 
        print(f'Welcome Back,{self.user_details[1]}!')
        
        if self.user_details[4] == 1:
          self.staff_portal()
        else:
          self.student_portal()            
      else: 
        print('Sign-in Failed...please check the username and password ')  
        self.home()

    except Exception as e :
      print(f'An unexpected error occured: {e}') 

  def student_portal(self):
    try:
        print('''
        1. Take a test 
        2. Go Back home
        #. exit
        ''')    
        user = int(input('Enter your choice: '))
        if user == 1:
          self.take_a_test()
          pass
        elif user == '#':
          exit()
        elif user == 2:
          self.home()
        else:
          print('Invalid choice, choose between 1 and 3')
          self.student_portal()

    except Exception as e:
      print(f'An unexpected error occured: {e}')

  def staff_portal(self):
      try:
        print('''
        Welcome to Staff Portal
              1. Add a test question
              2. Edit a test question
              3. Delete a test question
              4. View students results
              5. View all questions
              6. View all students 
              7. Make a student a staff
              8. Go back home
        ''')    

        user = int(input("Enter your choice: "))
        if user == 1:
          self.add_test_question()
          self.staff_portal()
        elif user == 2:
          self.edit_test_question()
        elif user == 3:
          self.delete_test_question()
        elif user == 4:
          self.view_all_students_with_scores()
        elif user == 5:
          self.view_all_questions()
        elif user == 6:
          self.view_all_students()
        elif user== 7:
          self.make_student_a_staff()
        elif user == 8:
          self.home()
        else:
          print('invalid choice please enter a choice between 1 and 8')
          self.staff_portal()


      except ValueError :
        print('Invalid input. please enter a correct number')
        self.staff_portal()
      except Exception as e :
        print(f'An error occured: {e}') 
      

  def add_test_question(self):
    try:
      question_text = input('Enter the question and options in this format... what is 2+2 ?')
      correct_answer = input('Enter the correct option...(A,B,C,D)').lower()
      result = super().add_question(question_text, correct_answer, self.user_details[0])
      print(result)
    except Exception as e:
      print(f'An unexpected error occurred : {e}')    

  def edit_test_question(self):
    try:
        question_id = int(input("Enter the ID of the question you want to edit: "))
        new_question_text = input("Enter the new question and options in this format... what is 2+2 ? (a)2 (b)4 (c)5  ")
        new_correct_answer = input("Enter the new correct option...(A,B,C,D)").lower()
        result = super().update_question(question_id, new_question_text, new_correct_answer)
        print(result)
        self.staff_portal()
    except ValueError:
        print("Invalid input. Please enter a number for the question ID.")
        self.edit_test_question()
    except Exception as e:
        print(f"An unexpected error occurred: {e}")  
    

  def delete_test_question(self):
    try:
        
        question_id = int(input("Enter the ID of the question you want to delete: "))
        result = super().delete_question(question_id)
        print(result)
        self.staff_portal()

    except ValueError:
        print("Invalid input. Please enter a number for the question ID.")
        self.delete_test_question()
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

  def view_all_students_with_scores(self):
        try:
            users_with_scores = super().view_all_users_with_scores()

            if users_with_scores:
                print(" All Students and Their Scores ")
                for user_data in users_with_scores:
                    print(f"Username: {user_data[0]}, Score: {user_data[1]}")
            else:
                print("No students found.")

        except Exception as e:
            print(f"An unexpected error occurred: {e}")
        finally:
            self.staff_portal()    

  def view_all_questions(self):
        try:
            questions = super().get_all_questions()
            
            if questions:
                print("All Questions")
                for q_id, user_id, q_text, answer,time_created in questions:
                    print(f"ID: {q_id}, Question: {q_text}, Correct Answer: {answer},Time Created:{time_created}")
            else:
                print("No questions found.")            
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
        finally:
            self.staff_portal()  

  def view_all_students(self): 
        try:
            users = super().get_all_users()            
            if users:
                print("All Registered Users")
                for user_data in users:
                    role = "Staff" if user_data[4] == 1 else "Student"
                    print(f"ID: {user_data[0]}, Username: {user_data[1]}, Email: {user_data[3]}, Role: {role},Time Created: {user_data[6]}")
            else:
                print("No users found.")
            
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
        finally:
            self.staff_portal()                  

        
  def make_student_a_staff(self):
        try:
            self.view_all_students() 
            
            user_id = int(input("Enter the ID of the student you want to make a staff member: "))
            
            result = super().make_user_staff(user_id)
            print(result)
            
        except ValueError:
            print("Invalid input. Please enter a number for the user ID.")
        except Exception as e:           
            print(f"An unexpected error occurred: {e}")
        finally:
            self.staff_portal()




#--------------------------------FOR STUDENTS--------------------
  # we are reusing the get all questions from the config.py 
  def take_a_test(self):
        try:
            questions = super().get_all_questions()
            
            if not questions:
                print("Sorry, no test questions are available yet... go and relax nd ensure you read because the case may not be o next time oakyy")
                self.student_portal()
                return

            score = 0
            
            for q_id, user_id, ques_text, correct_answer in questions:
                print(f"Question: {ques_text}")
                user_input = input("Your answer: ").strip().lower()
                
                if user_input == correct_answer.strip().lower():
                    score += 10
                    print("Correct!")
                else:
                    print(f"Incorrect. The correct answer was: {correct_answer}")

            user_id = self.user_details[0]
          
            
            print(f"Test Completed")
            print(f"Your final score is: {score} out of {len(questions)*10}")
        
        except Exception as e:
            print(f"An unexpected error occurred during the test: {e}")
        finally:
            self.student_portal() # Always return to the student portal      
          

  def check_my_result(self):
        try:
            user_id = self.user_details[0]
            
            score = super().get_user_score(user_id)
            
            if isinstance(score, int):
                print(f" Your Result")
                print(f"Your current score is: {score}")
        
            else:
                print(score) 
            
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
        finally:
            self.student_portal()              





  

my_app =MyCBT (db = 'freshstart') 
my_app.home()



