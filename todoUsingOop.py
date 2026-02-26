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


    

task1 = Task('Learn oop')


task2 = Task('learn python')
task2.mark_complete()
task2.show()

task3 = Task('learn pandas')
task3.show()