# modes
# r : read only
# x: create
# w: write only
# a: append
# b:binary mode
# 


# file= open(r'C:\july_python\cbtapp.py',mode='r')
# print(file.read())
# # file.close()

# with open(r'C:\july_python\cbtapp.py',mode='r') as file:
#   print(file.read())
#   print(file.readline(34))
#   print(file.readlines(234)[9])

# write mode is a crazy thing ...it will  erazse the entire thing and then write new things in there...
# to create a file 
# file = open(r'text.png','a')#to add
# file.write('hekko,world!')   

# file = open(r'text.png','w')#to eraze and write something
# file.write('hekko,world!')   

# file = open(r'text.png','w')
# file.write('hekko,world!')   

# file = open(r'text.png','w')
# file.write('hekko,world!')

import os,shutil
# print(os.environ)
# os.system('pip install colorama')

# print(os.path.dirname('python_july'))
# print(os.path.expanduser('~'))# this checks for the base directory 
# os.mkdir('new_folder')# this creates a directory 
# os.rmdir('new_folder')# Removes directory
# os.path.exists(r'cbtapp.py')


# file =r'newfolder\text.txt'
# if not os path.exists(file):
#     os.mkdir('newfolder')
#     with open(file,'w') as f:
#         f.write('hello,world!')
# else:
#     print('file already exists')
#     #os.rmdir('newfolder)
#     # os.removedirs('newfolder')
#     # shutil.rmtree('c:\\')#to delete an entire folder with its content...
            
# dATACLeaning
# with open('president_height.csv') as file:
#     data= file.readlines()
#     data.pop(0)
#     # print(data)

#     names=[]
#     heights=[]

#     for each in data:
#         splited = each.split(',')
#         # print(splited)
#         names.append(splited[1])

#         height= int(splited[2].strip('\n'))
#         # print(height)
#         heights.append(height)
#     # print(names)    
#     # print(heights)
#     for name,height in zip(names,heights):
#         if height ==max(heights):
#             print(f'{names} is the tallest and this{height}cm')
#         elif height== min (heights):
#             print(f'{name} is the shortest with the height of {heights} cm')


# import datetime as dt
# nw = dt.datetime.now()
# # nw=dt.datetime(2010)
# print(nw.month)
# print(nw.date())

# print(nw.strftime('%y'))
# print(dt.datetime.strptime('2/12/2021','%d/%m/%Y'))
# print(dt.datetime.strptime('Tuesday,August 19,2025','%A,%B%d,%Y'))

# def assign_grade():
#     if score >=70:
#         A.append(scores)
#     elif score >=60:
#         B.append(score)
#     elif score>= 45:
#         C.append(scores)
#     elif score>= 35:
#         D.append(scores)
#     else:
#         F.append(scores)



# with open('student_grades.csv') as file:
#     data= file.readlines()
#     data.pop(0)
#     # print(data)

#     names =[]
#     scores =[]
#     grades =[]


#     A = []
#     B = []
#     C = []
#     D = []
#     F = []

#     for each in data:
#         splited= each.split(',')  
#         # print(splited)  
#         names.append(splited[0])    

#         score= int(splited[1])

#         scores.append(score)

#         # grade.append(grades)
        
#     # print(names)    
#     # print(scores)
#     for name,score in zip(names,scores):



    # print(grade)# This might not be as useful because the grades arent correct...

# Define the input filename directly
data = "student_grades.csv"

graded_students = {
    'A': [],
    'B': [],
    'C': [],
    'D': [],
    'E': [],
    'F': []
}

with open(data, 'r') as data:
        header = data.readline() 
        for  x in data:
            splitted = x.strip().split(',')
            
            if len(splitted) != 3:
                print(f"Skipping malformed line: {x.strip()}")
                continue

            name = splitted[0]
        
            score = int(splitted[1])
            print(f"Skipping line with invalid score: {x.strip()}")

            correct_grade = ''
            if score >= 70: 
                correct_grade = 'A'
            elif score >= 60: 
                correct_grade = 'B'
            elif score >= 50: 
                correct_grade = 'C'
            elif score >= 40: 
                correct_grade = 'D'
            elif score >= 30: 
                correct_grade = 'E'
            else: 
                correct_grade = 'F'
            
            
            graded_students[correct_grade].append((name, score))

    
        for grade, students_list in graded_students.items():
            output_filename = f"grade_{grade}.txt"
        
    
with open(output_filename, 'w') as outfile:
        outfile.write(f"Students with Grade {grade}:\n")
            
    
        if students_list:
                for name, score in students_list:
                    outfile.write(f"- {name}: {score}\n")
        else:
            outfile.write("No students in this grade category.\n")
        print(f"Generated {output_filename}")



