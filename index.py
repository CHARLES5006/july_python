# output command 
# commenting:single and multi line commenting


# 1. variable name 
# 2. assignment operators
# 3. value 

# bottle  ="water"

# print("This is a bottle of",bottle,"you know.")
# print("man is a being ")

# assignment
# concatenation,data types

# output command 
# commenting:single and multi line commenting'''


# 1. variable name 
# 2. assignment operators
# 3. value 

# bottle  ="water"


# print("This is a bottle of",bottle,"you know.")
# print("man is a being ")

# -------------------------concatenation-------------------
# print('this is a bottle of ', bottle, " you know. ") 
# using the comma
# print("This is a bottle of " +str(bottle) + " you know .")
# using the str sign if the variable value is an int but you want to use it with a string

# print(f'This is a bottle of{bottle}you know.')

# assignment
# concatenation,data types
# concatenation is the joining of two or more variables together using + sign
# integer= numbers without decimal points int
# float=these have decimals
# boolean= true or False bool

# Rules guiding variable declaration 
# 1. a variable name can only start with alphabet or underscore
# 2. variable declaration doesn't  allow spaces
# 3. avoid using python keywords
# casing
# i. pascal casing = TheManIsAGenius
# ii. snake casing = first_Name
# iii. camel casing = firstNameOfTheStudent

# patient_name = "john smith"
# types of variable declaration
# 1. single variable single value
firstname = 'charles'
# 2.single variable multiple value
names = 'paul','charles', "Damilare"

# 3.multiple variable single value
# x = y = z = 20
# x += 10
# print (x)

# 4.multiple variable multiple value
x, y, z = 10,20,30

# first_name = 'Charles'
'''Course = 'DataScience'
school = "SQi college of ict osogbo"
favourite_food = "eba"'''

# print(f'my name is {first_name} I am studying {Course} at {school} and my favourite food is {favourite_food}')
# about_me = "my name is " + first_name + " i am studying " + Course + " at " + school + "  and my favourite food is " + favourite_food
# print(about_me)  

# python datatypes
# 1. Number data types;e.g int,float,complex
# 2. text type;e.g str
# 3.sequence type; e.g list,tuple,range
# 4.mapping type: dict()
# 5. boolean type:bool()
# 6.set type: set
# binary type: byte(),bytearray()....




'''print(ord('d'))
print(chr(10000))'''

# val = "damilare"
# print(val[3])

# print(bin(400))


# types of encoding format: utf8,utf16,utf32,utf64... the 8 ,16,32,64 are all bits


# number data types
# i.int
# val = 10
# print(type(val))
# ii. float
# variab = 22.33
# print(type(variab))

# bag = ['item1','item2','item3']
# bag = ('item1', 'item2', 'item3')
# bag = ('item1')
# bag = ['item1']
# print(type(bag))

# OPERATORS IN PYTHON
# 1. Arithmetic operators
a = 10
b = 3
'''
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)
print(a**b)
print(b^a)
'''
'''2. Assignment Operators
x = 5
x + = 3
print(x)'''

''' 3. comparison(relational) operators: ==,>,<,>=,<=,!=
print(a==b)
print(a>b)
'''

# 4.logical Operators
'''x = 25 
is_sunny = True
print(x> 20 and is is_sunny)
print(not is_sunny)'''


# 5. Conditional Statements 
'''"IF it's raining, THEN I'll take an umbrella."
"IF the traffic is bad, ELSE IF it's moderate, ELSE I'll drive."
In Python, we use if, elif (short for "else if"), and else keywords for this.'''
'''
# EXAMPLE:
# if statement
if condition:
    print("The condition is true!")

# if-else statement
temperature = 25
if temperature > 30:
    print("It's a hot day!")
else:
    print("It's not that hot.")

# if-elif-else statement
score = 85
if score >= 90:
    print("Grade: A")
elif score >= 80: # This is checked if the first 'if' was False
    print("Grade: B")
elif score >= 70: # This is checked if the previous 'elif' was False
    print("Grade: C")
else: # This is executed if all above conditions were False
    print("Grade: D or lower")
'''



'''
                    # CALCULATOR
print('Welcome to our calculator machine')                    
num1 = float(input("Enter first number: "))
Select_operator = input("Enter operator (+, -, *, /,**,%): ")
num2 = float(input("Enter second number: "))
# num2 = float(input("Enter third number: "))


if Select_operator == '+':
    result = num1 + num2
    print(f"Result: {result}")

elif Select_operator == '-':
    result = num1 - num2
    print(f"Result: {result}")
elif Select_operator == '/':
    result = num1 / num2
    print(f"Result: {result}")

elif Select_operator == '*':
    result = num1 * num2
    print(f"Result: {result}")

elif Select_operator == '**':
    result = num1 ** num2
    print(f"Result: {result}")

elif Select_operator == '%':
    result = num1 % num2  
    print(f"Result: {result}")

else:
    print("Invalid operator.")


'''

'''
x = 34
y = 54
result = x + y
print (result)'''

# 6.bitwise operators
'''print(bin(10))
print(bin(2))
print(bin(~10))
print((10 & 5))'''


# PYTHON STRINGS
# string special characters: escape characters,
''' 
\n ---next line
\t ---tab 
\r ---return
\b ---backspace
\f
''' 

'''name = 'klauding  @#$%%$#'
print(name[2:])
print(name[2:4])

print(name.upper())
print(name.capitalize())
print(name.strip('% @#$%%'))
print(len(name))

user = input ("Blue is a primary color, yes or no ?")
if user.strip().lower() == 'yes':
    print('correct,you sabi')
else:
    print('Otondo')

'''

# more operations on strings
# Student = 'Paul'
course ='Data analysis'  
#print(f"my name is {student}. I am studying {course}")
#print("My name is {0}. I am studying {1} " .format(student,course))
exp = "hello, i'm glad to be a part of the awesome family. i hope i will never regret joining the family ."
# print(len(exp))
# print(len(exp.split('a'))) how many times you get to split where you see a
# print((exp.split('a')))just split with the letter a
# print(exp[71:77]) #it finds letters from 71th position to the 77th
# print(exp.isalnum()) #"this function is used in password checks and username most commonly used in input "


# lis_t =['my', 'name', 'is', 'damilare']
# print(' '.join(lis_t))

# string operations




CHARLES ='read on python string function,lists,for loop and document in your python note-book,create a cbt question app and answer and marking guide and create a multiplication table'
# PYTHON COLLECTIONS: list,tuple,set, dictionary.
list = 'a class in python, ordered, can be indexed, mutable or changeable, allows duplicate value'
'''FRUITS =['Apple' ,'Pawpaw', 'Orange','Pawpaw']
print(FRUITS[0:2])# this is to slice the items from zero to the item before the second on index thats 0,1
print(FRUITS[0][0])#this goes to the 0indexed item and print the letter on the zero spot

FRUITS[-1] ='cherry'#tells the fruit that the item on index -1(that is first from the back) and replace it with cherry 
print(FRUITS)
note='to append means to add something (just one item o)to the list' "to extend means to add more to the list"
FRUITS.append('cashew')
FRUITS.extend('nad' 'cherry' 'orangutan')
FRUITS.insert
'''


'''
scores =[90,45,32,70,34,45]


total = 0
for x in scores:
total += x

print(total)
'''


# --- =-----------------TUPLE---------------
#it can be indexed,ordered,allows duplicate values and it is immutable/not changeable
#tuple()
# the difference between ("ade") and ("ade",) is that the latter is a string and another is a tuple
fruits = ('apple','pawpaw','orange','pawpaw')
# print(type(fruits))
# print(fruits[0:3])
# print(fruits.count('pawpaw'))
#print(fruits.index('pawpaw',2,4))


# ------------------unpacking---------
'''
w,x,y,z = fruits
x(0) ='cherry'
print(tuple(x))
'''

#SET
# this is an opposite of list
# they aren't ordered, they are immutable, cannot be indexed, it doesnt allow for duplicate value
# it can be represented by {}, or emptyset()
names ={'ope','ola', 'kaira','ope','kaira','oje'}

'''names.update(("Abimbola",))
names.add(("Abimbola"))
names.remove("OPE")#key error because we dont have uppercase ope, this specifies the one we want to remove but .pop just does it randomly 
names.discard("ope")
names.clear()#clears the entire set and prints out an empty set
names.pop() #it would pop an item randomly and 
print(names)
'''
'''
setA ={2,3,4,5,8,2,3,9,10,6,7,7,1}
setB = {3,4,5,11,12,13,18}
setC = {1,3,5,6}

print(setA)
print(setA.issuperset(setB))
print(setC.issubset(setA))
print(setB.isdisjoint(setB))

print(setA.union(setB))
print(setA.intersection(setB))
print(setB.difference(setA))
print(setA.symmetric_difference_update(setB))
print(setA.symmetric_difference_update(setB))
'''
        
# -------------------cbt-------------
'''
Questions=[
'1. what is the capital of Nigeria a. Abuja b.Lagos ',
'2. what is the capital of japan a. tokyo b. Dutse ',
]
Answers =['a','a']
marks =[10,2]
score =0

for quest,ans,mark in zip(Questions,Answers,marks):
    print(quest)
    user = input('answer: ').strip().lower()
    if input ('answer: ').strip().lower() == ans:
        score += mark
print(f'score is{score}/sum{marks}')

quiz =[
('1. what is the capital of Nigeria a. Abuja b.Lagos ','a',10)
('2. what is the capital of japan a. tokyo b. Dutse ','a',2)
]
for ques,ans,mark in quiz:
    print(mark)
'''

#Dictionary
'''user ={
    "name":"John Doe",
    "age":25,
    "hobby": ['singing','drawing'],
    "address":{
        "state":" Osun State",
        "country": 'Nigeria'
    } 
}

user['names'] = 'Mary Joe'
user.update({'is_staff':True })
user.update({'name':'Mary Joe'})
print(user.get('names','not found'))
user.popitem()
user.pop('name')
user.clear()
user.setdefault('is_active',True)

print(user)

print(' i am here')
print(user['hobby'][0])
print(user['address']['state'])

print(user.keys())
print(user.values())
print(user['address'].values)

print(user.items())

ques_ans ={
    '1. what is the capital of Nigeria a. Abuja b.Lagos '
    '2.  what is the capital of japan a. tokyo b. Dutse'
}
#for qs,ans in the ques_ans.items():
# print(qs) 
'''

'''
print('welcome to quiz')
student_db =[]
no_of_students =int(input('how many students are taking this test?'))
for i in range (no_of_students):
    print(f'provide the details of student{i+1}')
    name = input(f'Student{i+1}name:')

    student={}
    student.setdefault('score',0)
    # student.update({"name":input("Name: "),"matriculation_number":input("matriculation number")})
    student['name'] =input('name: ')
    student['mat_no'] = input('Matric No: ')

    '''
'''student ={
        'name':input('name: ')
        'matNo': input('Matric No: '),
        "score": 0
    } 
'''   
'''
    student_db.append(student)
for student in student_db:
    print(f'it\'s time for your test{student.get('name')}')


    #the test
    ques_ans ={
        '1. what is the capital of nigeria a.abuja b.Lagos':'a',
        '2. what is the capital of Japan a.Tokyo b.Dutse':'a'
        }
    for qs,ans in ques_ans.items():
        print(qs)
        user = input('Answer: ').strip().lower()
        if user == ans:
            student['score'] +=10
        elif user != ans:
            student['score'] -=10
# print(student_db)

scores =[student['score']for student in student_db]
names = [student['names'] for student in student_db]


i_max = 0
i_min = 0
for score in scores:
    if score == max(scores):
        ind_max =scores.index(score,i_max)
        max_student = names[ind_max]
        i_max =ind_max + 1
        #i_max +=1

        print(f"{max_student} had the highest score which is {max(scores)}")

    elif score == min(scores):
        ind_min = scores.index(scores,i_min)
        min_student = names[ind_min]
        i_min = ind_min + 1   
        print(f'{min_student} had the lowest score which is {min(scores)}')
if max(scores) == min(scores):
    print('there is a tie')        '''



# -----------------------------------------while loop

# african kitchen
# meat =10
# while meat >0:
#     meat -=1
#     print("eat oo tifunloron...remaining",meat)
#     if meat == 3:
#         print('no meat',meat)
#         break

# ticket machine
ticket =10
# while ticket > 0:
#     age = int(input("your age: "))
#     if age >=18:
#         ticket -=1
#         print('take your ticket,remaining', ticket)
#     elif age <18:
#         print("go away the party is not for children")
#     elif age >60:
#         print('oga mi enter inside it is free for you')
#     if ticket <=3:
#         print("no ticket again ooo")
#         break       
#another approach to it 
# while ticket >0:
#     age = int (input("your age "))
#     if age <18:
#         print("too young")
#         continue
#     ticket -= 1
#     print('take your ticket ')

# password application and numbers of trials
# password = 12345
# while password == int(1234):
#     passcode= int(input("enter your password "))
#     print("correct password,welcome to your phone ")
#     if password !=int(1234):
#         print("oga drop this phone its not your own!")


# max_retry = 5
# while max_retry > 0:
#     max_retry -= 1
#     password =input('password') 

#     if password != '1234':
#         print(f'wrong password {max_retry} attempts remaining ') 
#         if max_retry ==0:
#             print('oga you thief phone ?')
#             continue  
#     print('proceed')

#     break


# assignment: build a todo app where the user would be able to update the todo,delete a part of it...
# setA =(2,3,4,5,8,2,3,9,10,6,7,7,1)
# setb =['2','3','4','5','8','2','3','9','10','6','7','7','1'].



for dam in range(99,0,-1):
    print(f'there are {dam} bottles of wine ake yur own and pass the rest')
    

# mis = ['charles',54,2.45]
# for i in mis:
#     print(i)
