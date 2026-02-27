import utils.transport
import utils.session

ls = []
try:
    with open("tasks.txt",'r') as f:
        ls = [line.strip() for line in f.readlines()]
except FileNotFoundError:
    pass
while True:
    
    print("\n 0 for exit, 1 for add , 2 for show, 3 for delete, 4 for clear all tasks")
    x = int(input("Enter a number: "))
    if x == 0:
        with open("tasks.txt","w") as f:
            for task in ls:
                f.write(task + '\n')
        print("Tasks saved. Goodbye!")
        break
    elif x == 1:
        task = input("Enter a task: ")
        ls.append(task)
    elif x == 2:
        if not ls:
            print("No task avilable")
        for i, task in enumerate(ls, start = 1):
            print(f"{i}.{task}")
    elif x == 3:
        if not ls:
            print("Nothing to delete")
        else:
            for i, task in enumerate(ls, start =1):
                print(f"{i}.{task}")
            delete_index = int(input("Enter task number to delete:"))
            if 1 <= delete_index <= len(ls):
                ls.pop(delete_index-1)
            else:
                print("Invalid number.")
    elif x == 4:
        if not ls:
            print("nothing to clean")
        else:
            ls.clear()
            print("All tasks cleared")
    else:
        print("invalid choice")

    
    
