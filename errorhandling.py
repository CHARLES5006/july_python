# types of error :
# runtime error 
# compile time error : vs code flags us that we have an error, phew only when you dont have eyes and then youre using another editor...

# error 500

# user = int(input('Number: '))
# print(user)#if user used text for number we get an error

array = [1,2,3,4,5,6]
# print(array[10])

# x =0
# using the try except block:
try:
  # print(x)
  print(array[10])
  user =int(input('Number: '))
except NameError as N:
  print(f'error: {N}')
except IndexError as I:
  print(f'error: {I}')  
except Exception as e:
  print(f'error: {e}')
else:
  print(user)      

finally:
  print('This will always run')#this will run either there is an error or not


