from config import CBT as CBT
from pwinput import pwinput



class MyCbt(CBT):
        activeUser = None
        def __init__(self, **kwargs):
          super().__init__(**kwargs)

        def home(self):
          print('''
                Welcome to your CBT
                1. Register
                2. Sign in
                3. exit
          ''')  
          user = input('options: ').strip()
          if user == '1':
            print(self.register())
            self.home()
          elif user == '2':
            print(self.SignIn)
            if user and user[4]== 1:
              self.activeUser
              self.staffPortal() 
            elif user:
              self.activeUser =user
              self.studentPortal() 
            else:
              print('Invalid credentials')  
              self.home()
          elif user == '3':
            exit()

        def studentPortal(self):
          print('''
                Welcome back {self.activeUser[1]}
                1.Take a test
                2. Check result
                3 go back home 
                *. exit
                ''') 
          user = input("Choice: ").strip()
          if user ==1:
            pass
          elif user==2:
            pass
          elif user == 3:   
            self.home()    
          elif user == 3:
            exit()

        
        def staffPortal(self):
          print(f'''
            Welcome back {self.activeUser[1]}
            1. View students 
            2. View Questions 
            3. Add Questions
            #. exit  
            ''')
          user= input("Choice: ")
          if user == 1:
            self.fetchStudents
          elif user == 2:


MyCbt = MyCbt (password ='password', db = 'users') 
MyCbt.home()   




def assign_grade(score):
        if score >=70:
            return 'A'
        elif score >=60:
            return "B"
        elif score>= 45:
            return "C"
        elif score>= 35:
            return 'D'
        else:
            return "F" 

wx