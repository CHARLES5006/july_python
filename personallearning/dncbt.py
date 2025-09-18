#CREATE  A MINI STUDENTS DATABASE
student_db =[]
No_of_students = int(input('how many students are taking this test ?'))
print('Hello, welcome to your test session.')

for i in range(No_of_students):
  print(f'provide the details of student {i+1}')


  student ={}
  student.setdefault('score', 0)
  student['Name'] = input(f'Student Name: ')
  student['Matric_No'] = input(f'Matric_No: ')

  student_db.append(student)
  #CALL EACH STUDENTS TO COME OUT ANS TAKE THEIR TEST ONE AFTER THE OTHER
for student in student_db:
  print(f'it\'s time for your test{student.get('Name')}')

    #NOW THE TEST QUESTION BANK
  questions_answers = {
            "1. Which of the following is used to define a block of code in Python ?\n a. Parentheses\n b. Indentation\n c. Curly Brackets \n d. Quotation Marks":"b",
        
            "2. What is the correct way to create a list in Python?\n a. my_list = {}\n b. my_list = () \n c.my_list = [] \n d. my_list = <>":"c",
  
            "3. Which keyword is used to start a for loop in Python?\n a.loop\n b. for\n c.while\n d. iterate": "b",

            "4. What is the output of 'Hello'.upper()?\n a. hello\n b. HELLO\n c. Hello \n d. Error": "b"
          }
print("Answer the following multiple-choice questions by typing the letter (a, b, c, or d).\n")
  
for ques,ans in questions_answers.items():
    print(ques)
    user =input('Answer: ').strip().lower()
    if user == ans:
      student['score'] +=10

scores =[student['score'] for student in student_db]
names =[student['Name'] for student in student_db ]


score_max =0
score_min =0
for score in scores:
    if score == max(scores):
        ind_max = scores.index(score,score_max)
        max_student = names[ind_max]
        score_max = ind_max + 1

        print(f"{max_student} had the highest score which is {max(scores)}")
    elif score ==min (scores):
      ind_min = scores.index(scores,score_min)
      min_student = names[ind_min]
      score_min = ind_min + 1
      print(f'{min_student} had the lowest score which is {min(scores)} ')
if max(scores) == min(scores):
    print('there is a tie')      





