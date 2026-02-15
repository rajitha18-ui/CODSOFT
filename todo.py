# -------- SIMPLE TO-DO LIST APP (CODSOFT TASK 1) --------

tasks = []

# Function to show menu
def show_menu():
    print("\n===== TO-DO LIST MENU=====")
    print("1.View Tasks")
    print("2.Add Task")
    print("3.Mark Task Completed")
    print("4.Delete Task")
    print("5.Exit")

# view tasks
def view_tasks():
    if len(tasks)==0:
        print("\nNo tasks available.")
    else:
        print("\nYour Tasks:")
        for i in range(len(tasks)):
            status="Done"if tasks[i]["done"]else "Not Done"
            print(f"{i+1}.{tasks[i]['title']}-{status}")

# Add task
def add_task():
    title = input("Enter task name: ")
    tasks.append({"title": title, "done": False})
    print("Task added successfully!")

# Mark completed
def complete_task():
    view_tasks()
    try:
        num=int(input("Enter task number to mark completed:"))
        tasks[num-1]["done"]=True
        print("Tasks marked as completed!")
    except:
        print("Invalid number.")

# Delete task
def delete_task():
    view_tasks()
    try:
        num=int(input("Enter task number to delete: "))
        removed =tasks.pop(num-1)
        print("Deleted:",removed["title"])
    except:
        print("Invalid number.")

# Main program loop
while True:
    show_menu()
    choice = input("choose option (1-5): ")

    if choice =="1":
        view_tasks()
    elif choice =="2":
        add_task()
    elif choice =="3":
        complete_task()
    elif choice =="4":
        delete_task()
    elif choice =="5":
        print("Thank you for using To-Do List App!")
        break
    else:
        print("Invalid choice,try again.")

      
    


