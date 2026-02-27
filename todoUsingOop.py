class Task:
    def __init__(self, title):
        self.title = title
        self.completed = False
    
   
    def mark_complete(self):
        self.completed = True
    
    def show(self):
        if self.completed:
            status = "X"
        else:
            status = " "
        print(f"[{status}] {self.title} ")  


class TodoList:

    def __init__(self):
        self.tasks = []

    def add_task(self):
        title = input("Enter a title: ")
        task = Task(title)
        self.tasks.append(task)
    
    def show_all(self):
        if not self.tasks:
            print("Nothing to show")
        else:
            for task in self.tasks:
                task.show()
    def remove_task(self):
        if not self.tasks:
            print("Nothing to remove")
        else:
            for i, task in enumerate(self.tasks, start=1):
                print(f"{i}. ", end="")
                task.show()
             
            id = int(input("Enter the task number to remove"))
            self.tasks.pop(id-1)



todo1 = TodoList()
todo1.add_task()
todo1.show_all()
todo1.remove_task()
todo1.show_all()