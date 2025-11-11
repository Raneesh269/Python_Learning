# tasks = []

# while True:
#     print("1.Add Task\n2.update Task\n3.remove Task\n4.Show Task\n5.Exit Task")
#     choice = input("Enter your choice: ")

#     if choice == '1':
#         num = int(input("How many tasks do you want to add: "))
#         for _ in range(num):
#             task = input("Enter the task: ")
#             tasks.append(task)
#     elif choice == '4':
#                 



def addTask(tasks):
    task_count=int(input("Enter how many task do you wish to enter : "))
    if tasks:
        new_id=max(tasks.keys())+1
    else:
        new_id=1
    for k in range(1,task_count+1):
        task=input(f"Enter the task {k} : ")
        tasks[new_id]={"task":task,"status":False}
        new_id+=1
    return tasks

def showTask(todos):
    for id,task in todos.items():
        status='Complete' if task['status'] else 'Incomplete'
        print(f"{id} --  {task["task"]} --  {status}")

def updateTask(todos):
    edit_task_id=int(input("Enter the task id to be updated : "))
    if edit_task_id in todos:
        edit_task=todos.get(edit_task_id)
        edit_task["status"]=not edit_task["status"]
        print("Task updated successfully")
        showTask(todos)
        return todos
    else:
        print("Id not found")
        return todos

todos={}
while True:
    print("1.Add task\n2.Update Task\n3.Remove task\n4.Show task\n5.Exit")
    try:
        choice=int(input("Enter your choice : "))
    except ValueError:
        print("Please enter valid choice number : ")
    except Exception as e:
        print(e)
        
    if choice==1:
        todos=addTask(todos)
    elif choice==2:
        todos=updateTask(todos)
    elif choice==4:
        showTask(todos)
    elif choice==5:
        break





