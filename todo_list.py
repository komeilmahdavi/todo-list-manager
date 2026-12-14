from task import Task

class ToDoList:
    def __init__(self):
        self.tasks_list = []
        self.last_id = 0

    def add_task(self, name: str, description: str, priority: str) -> object :
        self.last_id += 1
        new_task = Task(self.last_id, name, description, priority)
        self.tasks_list.append(new_task)
        return new_task
    
    def get_all(self) -> list:
        return self.tasks_list

    def remowe_task(self, task_id: int) -> bool:
        for i, task in enumerate(self.tasks_list):
            if task.id == task_id:
                self.tasks_list.pop(i)
                return True
        else:
            return False 

    def search(self, keyword: str) -> list :
        res=[]
        for task in self.tasks_list:
            if keyword.lower() in task.name.lower():
                res.append(task.name)
        return res 
    

work=ToDoList()
work.add_task("study","astarday","low")
work.add_task("udmoz","sunday","high")
work.add_task("prog","friday","medium")
print(work.search("ud"))