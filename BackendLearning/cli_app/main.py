from storage import load_tasks, save_tasks

def main():
    tasklist = load_tasks()
    while(True):
        print("Welcome to my todolist app!")
        print("type 1 to add a task;")
        print("type 2 to delete a task;")
        print("type 3 to show tasklist;")
        print("type 4 to leave;")

        choice = int(input('please chose a number:'))
        if choice == 1:
            add_task(tasklist)
        elif choice == 2:
            delete_task(tasklist)
        elif choice == 3:
            show_task(tasklist)
        elif choice == 4:
            save_tasks(tasklist)
            break
        else:
            print("please input correct number.")

def add_task(tasklist):
    task = input("plz input your task:")
    tasklist.append(task)
    print()

def delete_task(tasklist):
    number = int(input("plz input which task you want to delete:"))
    if number <= len(tasklist):
        tasklist.pop(number-1)
    else:
        print("plz input correct number.")
    print()

def show_task(tasklist):
    for i in range(len(tasklist)):
        print(tasklist[i])
    print()

if __name__ == "__main__":
    main()