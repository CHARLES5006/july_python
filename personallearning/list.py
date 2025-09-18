#my new section
nums = ["charles",'coco','kabooms',]
# print(nums[0])
# print(nums[:-2])

names =['bavin','makumo','john','olaitan']
values = [[9.5,'marvin',25,], ['fire in my bones','the goofy guy','kamo eleja', 'omo iya elepa']]
# values[0].remove(9.5,)#it removes just one item as values not index
# print(values[1])
# print(values)

'''
mil = [names,values]# this calls the above lists together and put them as nested list
# print(mil)
names.insert (2, 234) #this goes to the index number of 2 and insert 234 but make sure to do it like this and print else it would gibe you none value
names.pop(2)#this removes john it functions based on index number if you dont specify the index it goes to remove the last element
names.extend(['teh',222])#extend the values 
names.remove('john') #it work based on values
sum(names) #this adds all the element
names.sort()#this sorts hierarchically
# print(names)
'''
# norms =[25,36,95,14,12,26]

# print(norms)

# data structure
# uses LIFO principles :last in first out principle...
'''1.pop 
2. stack


IN LIST WE CAN CHANGE VALUES ND IN TUPLES WE CANT
'''


'''
# ----------------------TUPLES-----------------
examples =(21,23,456,34,21)
example.count
print(examples)
'''

# ---------------------------SET----------------
# SET DOESN'T FOLLOW THE SEQUENCE AT WHICH YOU TYPE , IT SHUFFLES
# it doesnt support repeated values

shawn = {22,23,14,98,89,63,98}
# print(shawn)


# more on data types in python
num =5
# print(id(num))
# print(num)#this wont print num because the interpreter understands that you're printing the number
x= 3
# print(type(x))

'''
datatypes:
1.None:null
2.numeric or numbers:float,int,complex,bool
sequence
3.list 
4.tuple
5.set
6.string
7.range
8.dictionary
'''
# rang(0,10)
eku = range(2,10,2)

# print(list(eku))


kemmy ={
'narvel':'cow',
'uyo':'meeh',
'kano':'aata'
}
# print(kemmy.keys())#this would print out narvel,uyo,kano
# print(kemmy)#this would print out all the entire thing
# print(kemmy.values())this would print cow,meeh,aata
# print(kemmy['kano'])#returns aata
# print(kemmy.get('uyo'))#returns 


                # ------------------------------------OPERATORS --------------------------------
'''1.Arithmetic operators(+,-,*,/)
2.Assignment operators(=)
3.Relational operators
4.Logical operators
5.Unary operators
'''
'''
x = 3
x += 2
x *=2
# print(x)

#  assignment operators
a,b =23,34
print (a)
print(b)

# unary operator
a = -a

# relational operators
print(a==b)
print (a!=b)
print(a>b)
print(a<b)
'''

# binary,decimal, hexadecimal
# print(bin(25)) 
# print(0o31)
# print(0 *f)



# ----------------------------SWAPPING VARIABLES IN PYTHON--------------------
a = 5
b = 6

# temp = a
# a= b
# b = temp

# use of formula:since python prints line by line 
# a = a+b # a becomes 11
# b = a-b #b becomes 5
# a = a-b #a becomes 6


# use another method of one line code:
# a,b = b,a



# print(a)
# print(b)


# --------------------------------------------------BITWISE OPERATORS--------------------------------
'''1 COMPLEMENT OPERATORS
2 AND (&)
3 OR(|)
4 XOR(^) 
5 LEFT SHIFT(<<)
6 RIGHT SHIFT(>>)
'''
# complement operators :
# finding complement, convert it to binary and then change the 0's to 1  and 1's to 0 ,then add 1 to it as it were then convert it to base 10 
# print(~12)

# bitwise AND and OR:
# print(13 & 16 )#convert it to base 2 and then carry out logical 'and'
# print(12|13)# convert it to base 2 and then carry out logical 'or' and then convert it back to base 10

# XOR operations:this explain the concept at which the numbers are converted to binary and then when then numbers  are same you'd get a zero and when they are opposite youd get a 1
# print(23^6)


'''

# ----------------------------------INPUT----------------
x = int(input("enter your first number")) 
y = int(input("enter the second number"))
z = print(int(x+y))



# to make user to enter one character
char = eval(input('enter a char')[0])
'''

# ----------------------------LOOPS IN PYTHON--------------------
# 1. FOR LOOP
# 2. WHILE LOOP

# WHILE LOOP:
# i = 1
# j = 1
# while i<=4:
#   print('man no be God')
#   i = i+1
#   while j<=5:
#     print('well money is not everything')
#     j=j+1
    # for a nested loop, the inner loop completes cycles before the outside ones runs
    # for your code to run on the same line do this
# while i<=4:
#   print('man no be God ',end='')
#   i = i+1
#   j=1
#   while j<=5:
#     print(' well money is not everything ,',end='')
#     j=j+1


# assignment
'''i=1
j=1
while i<=99:
  if i % 3 !=0:
    print(i)
  i= i+1
  while j<=99:
    print(j+3)
    j+=3
'''
# -------------FOR LOOP-----------
# mis = ['charles',54,2.45]
# for i in mis:
#   print(i)

# for i in range(1,20):
#   if  i%5!=0:
#       print(i)


# for i in range (1,501,):
#   x = i*i
#   if x <=501:
#       print(x)

# BREAK,CONTINUE AND PASS 
# candy_maker =int(input('how many candies do you want?')) 
# i=1
# while i <= candy_maker:
#     if i >=10:
#       print('no you cant have more than 10 candies you\'d get pile')
#       break
#     print("candy ") 
#     i+=1     
# print('Bye')         


# for i in range (1,30):
#   if i%2==0 or i%3==0:
#     continue
#   print (i)
# print('bye')    


# for i in range (1,30):
#   if i%2==0 or i%3!=0:
#     pass
#   else:
#     print (i)
# print('bye')    

# for i in range (1,50):
#   x =i%1 and i
#   if x<=50:
#     print(x)

# for i in range(4):
#   for j in range (4):
#     print('# ', end='')

#   print()  
  # this will print a square

# for i in range(4):
#   for j in range(1+i):
#     print('# ',end='')


#   print()
# this will print a triangle 

# for i in range (4):
#   for j in range (4-i):
#       print('# ',end='')

#   print()

# for i in range (0,9):
#   for j in range (1+i):
#       print(j+1,end='')

#   print()
#ascending order

for i in range (0,9):
  i+=1
#   for j in range (9-i):
#       print(j,end='')

#   print()

#FOR ELSE
# nums =[12,13,15,16,17,18,19,20]
# for num in nums:
#     if num % 5 ==0:
#       print(num)
#       # break
# else:
#   print('Not-found')    


'''
num =int(input('enter your number')) 
for i in range(2,num):
  if num%i==0:
    print('not prime')
    break
else:
    print('prime')  

'''
# --------------------FUNCTIONS------------
# def greet():
#   print('hello') 
#   print('Good morning')

# def add_sub (x,y):
#   c = x+y
#   d = x-y
#   print(c,d)
# add_sub(5,4)  

# def person(name,age):
#   print(name)
#   print(age)

# person(age= 27, name= "ade")

# operations in functions 
# def sum(a,*b):
#   c = a
#   for i in b:
#     c = c+ i
#     print(c)
# sum(23,2,12,23) 


# KWARGS
# def person(name,**data):
#   print(name)
#   print(data)
# person('navin',age=38,city='MUMBAI',phone=2345)  
# note: to pass keywords while calling your functions you'd use the double asteriks,this allows you to be able to write out a few information without declaring them



# GLOBAL AND LOCAL VARIABLE
# when you have the same variable name both inside nd outside the function like below, the preference would go for the inside one then the outer part is considered
# you cannot have  a global and local variable in the same function but, you can call it off 
# age = 10#this is a global variable
# def something():

#   global age 
#   age = 16
#   print('in age', age)# this is a local variable
# something()
# print('out age ',age)  


# passing a list in a function 
def count(lst):
  even =0
  odd =0

  for i in lst :
    if i%2==0:
      even+=1
    else :
      odd+=1  
  return even,odd


lst =[12,23,24,45,65,33,21,98]

even, odd = count(lst)

# print(f"number of even is  {even}")
# print(f'number of odd is {odd}')

'''
def name_count(name):
  letters_above_4 =0
  letters_below_4 =0

  for letter in name:
    if letter > 4:
      letters_above_4 +=1
    else letter <=4:
      letters_below_4 +=1 
  return even,    
'''
'''
from numpy import *

vals = array('i',[5,9,6,7,4,3])
# print(vals)

# print(vals.buffer_info())
newArr = array(vals.typecode,(a*a for a in vals))
for e in newArr:
  print(e)

while i<len(newArr):
  print(newArr[i])
  i+=1
'''


# FIBONACCI SEQUENCE: THIS IS THE addition of the previous number and the other  to get the next
def fib(n):
  a= 0
  b= 1
  
  print(0)
  print(1)
  for i in range(2,n):
    c = a+b
    a = b
    b = c
    print(c)
fib(6)

# def fib(n):
#   first_num = int(input('enter your first number: '))
#   second_num = int(input('enter your second number: '))

#   result= first_num + second_num 
#   fibo = result - second number  

