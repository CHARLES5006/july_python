database =[]
questions_db ={}

def home():
    print('''
        1. Register
        2. Student Portal
        3. Staff Portal
        #. Exit

    ''')

    user = input("choice")
    if user == '1':
        register()
    elif user == '2':
        studentportal()
    elif user == '3':
        staffPortal()
    elif user == '#': 
        exit()
    else:
        print('Invalid Option.Try again')
        home()

def register():
    student = {
    'name': input('Name: ').strip(),
    'email': input ('Email: ').strip(),
    'password': input('password: ').strip(),
    'score': 0
}
    database.append(student)
    print('registration successful') 
    studentportal()

def studentportal():
    print('sign in as a student')
    email = input('Email: ').strip()
    password =input('password: ').strip()

    for student in database:
        if student['email'] == email and student['password'] == password:
            studentPage(student)
    print('Invalid credentials.Proceed to higher')
    home()

def staffPortal():
    print('''
          1. Update questions
          2. view all students
          3. view all questions
          *. go back
          #. exit  
        ''')     

    user = input('choices: ' ).strip()
    if user == '1':
        updateQuestion()
    elif user == '2':
        allStudent()
    elif user =='3':
        allQuestions()
    elif user =='*':
        home()
    elif user == '#':
        exit()
    else:
        print('invalid Options. Try again\n')
        staffPortal()
            
def updateQuestion():
    question = input('Question: ')
    answer = input('Answer: ')

    question_db.update({question:answer})
    print('Question Added Successfully')
    user = input('press enter to add more or 1 to stop: ')
    if user =='1':
        staffPortal()
    updateQuestion()

def allQuestions():
    print(questions_db)
    staffPortal()
def allStudents():
    print(database)
    staffPortal()

def studentPage(student):
    print(f'''
    Welcome back {student['name']}
    1. Take a test
    2. check result 
    * Go back to home
    #. exit 
          
    ''')
    user = input('choice:')      
    if user == '1':
      takeTest(student['email'])
    elif user =='2':
        result = checkResults(student['email'])
        print(f'score: {result}\n')
        studentPage(student)  
    elif user == '*':
        home()
    elif user == '#':
        exit()
    else:
        print('invalid option.try again\n')
        studentPage(student)

def checkResults(email):
    for student in database:
        if student['email'] == email:
            return student['score']

    return 'Not found' 

def takeTest (email):
    currentStudent ={}

    for student in database:
        if student['email'] == email:
          currentStudent = student
    if currentStudent:
        print(f'{currentStudent['name']} take your test.\n')
        for quest,ans  in questions_db.items():
            print(quest)
            if answer == ans:
                currentStudent['score'] += 10
        #update student info into the db
        for student in database:
            if student['email'] ==email:
                #student ['score]= currentStudent['score'] 
                student.update({'score': currentStudent['score']})

        print(f'Test completed{['name']},you scored {currentStudent['score']}')
        studentPage(currentStudent)
    else:
        print('how did you get here in the first place!\n')
        home()
    print('')
home()            



                

    