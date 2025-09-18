# this is  a concept of programming that deals with us seeing everything as an object
# object is anything that has properties and can perform a function 

# name = str('cooler')

# class Human():
#   name = 'Karl Johnson' #public
#   __gender ='male' #private data /property

#   def __init__(self,your_name):
#     self.name = your_name
#     print(f'welcome {self,name}')

#   def get__gender(self):
#     return self.__gender

#   def change_gender(self,gender):
#     self.__gender = gender  

#   paul = Human()
#   print(type(paul))
#   print(paul.name)
#   print(paul.gender)


#   dan =  Human('Daniel Olowe')
  # dan.change_gender("others")
  # print(dan.get_gender())

# encapsulation is what determines the visibility of a property
# to make a property private you use double underscore 

'''
class Car:
  __brand = None# private
  owner = None #public

  def __init__(self,brand,owner):
    self.__brand = brand 
    self.owner =owner
    print(f'This is a {self.__brand} car. owned by {self.owner}')

mycar =Car('Audi','Damilare') 

Charlescar =Car('toyota','Charles')

'''

# ------------------INHERITANCE----------------
# class Parent:
#   __surname = 'Sunday'

#   def __init__(self,firstname,hobby):
#     self.firstname = firstname
#     self.hobby = hobby


#   def get_surname(self):
#     return self.__surname
  

# parent = Parent()
# print(parent.get_surname())

# class Child(Parent):
#   def __init__(self,firstname,hobby,age):
#     super().__init__(firstname,hobby)
#     self.firstname =firstname
#     self.hobby = hobby
#     self.age = age 

#   def get_fullname(self):
#     return self.firstname + '  ' + self.get_surname()
  
#   def describe(self):
#     print(f'i love {self.hobby}')

# child = Child('Ade', 'Singing', 23)  

# child = Child()
# print(child.get_fullname())  



# let's hack
# child = Child()
# child._Child__firstname = 'Ade'
# print(child.get_fullname())


#scripts
# module e.g time, random, datetime
# library e.g numpy, panda,matplotlib.
# framework e.g, django,flask



# scripts is any python file but modules are any script that has an exportable functions
# libraries are combo of one or more modules ,they are basically a folder
# framework are like bootstrap to css , they are a set of codes from a particular programming  language applied to that same programming language to make work easier.
# import time
# print('loading...')
# time.sleep(2)
# print('done')



import time,datetime as dt,random
from PIL import Image,ImageDraw,ImageFont 
# print('loading...')
# print(dt.datetime.now())

# random.seed(300)
# print(random.randint(100000000,20999999999)) account number generator

img = Image.new('RGB',(400,200), color = 'blue')
#load a font 
font = ImageFont.truetype("arial.ttf",40)

draw =ImageDraw.Draw(img)

#add text

draw.text((50,50), "Hey It's Charles the dev", fill = "Gold", font = font)

# saveimage
img.save('text_image.png')




# Git:
# collaboration, backup, track_record