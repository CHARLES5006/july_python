tasks = []
name = input('Enter your name: ')
print(f'Hey {name}, you\'re welcome to your to-do list, what\'s the plan for the day?  ')

def home():
    print("To-Do List Menu ")
    print("1. Add a new task")
    print("2. View all tasks")
    print("3. Delete a task")
    print("4. Edit a task")
    print("5. Exit ")
    

    user = input("Enter your choice : ").strip()

    if user == '1':
        add_task()
    elif user == '2':
        view_tasks()
    elif user == '3':
        delete_task()
    elif user == '4':
        edit_task()     
    elif user == '5':
        print(f"Goodbye {name}")
        exit()
    else:
        print("Invalid choice. Please enter a number between 1 and 5.")
        home()


def add_task():
  print('write your task here ... ')
  task = {
    'task_name': input('task name: ').strip().lower(),
    'duration': input('enter the duration for the task in minutes: ').strip().lower()
  }
  tasks.append(task)
  print(f"your task {task['task_name']} is saved ")
  decision()

def decision():
  user = input('''
      do you want to add more tasks?
      1. yes 
      2. no
      3. view tasks
    choice: 
            ''')
  
  if user == '1':
    add_task()
  elif user== '2':
      home()
  elif user == '3':
      view_tasks()
  else:
      print ('invalid input')
      decision()        

def view_tasks():
  if len(tasks)==0: 

    print('\n you need to add some tasks to make your day')
    add_task()

  print("Your to do list")
  for item_number,task in enumerate(tasks, 1):
    print(f'{item_number}.{task['task_name']},for {task['duration']} minutes')
  
  decision()

def delete_task():
  if len(tasks)==0: 

    print('\n you need to add some tasks to make your day')
    add_task()

  print("Your to do list")
  for item_number,task in enumerate(tasks, 1):
    print(f'{item_number}.{task['task_name']},for {task['duration']} minutes')   

  user =  input('Enter the number of task you want to delete or press x to cancel: ').strip().lower()
  if user == 'x':
    print('Task deletion cancelled.')
    decision()
    

  ind= int(user) - 1

  if ind >=0 and ind < len(tasks):
    removed_task = tasks.pop(ind)
    print(f"Task '{removed_task['task_name']}' has been successfully deleted.")
    decision()
  else:
    print("Invalid task number. Please enter a number from the list .")
    delete_task() 



def edit_task():
  if len(tasks)==0: 
    print('\n you need to add some tasks to make your day')
    home()
    return
  
  print("\nYour to-do list")
  for item_number, task in enumerate(tasks, 1):
        print(f'{item_number}. {task['task_name']}, for {task['duration']} minutes')

  while True:
    user= input("Enter the number of the task you want to edit (or 'x' to cancel): ").strip().lower()
    if user == 'x':
        print("Task editing cancelled.")
        home()
        return

    task_number = int(user)
    index = task_number - 1

    if 0 <= index < len(tasks):
      new_task = input("Enter the new task name: ").strip().lower()
      new_duration = input("Enter the new duration in minutes: ").strip().lower()

      tasks[index]['task_name'] = new_task
      tasks[index]['duration'] = new_duration
                
      print(f"Task {task_number} has been successfully updated.")
      view_tasks()

    else:
      print("Invalid task number. Please enter a number from the list.")  
      decision()  



home()
  

