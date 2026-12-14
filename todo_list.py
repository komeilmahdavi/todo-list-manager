from task import Task
import csv


class ToDoList:
    
    def __init__(self):
        self.tasks_list = []
        self.last_id = 0
    
    def add_task(self, name: str, description: str, priority: str) -> Task:
        self.last_id += 1
        new_task = Task(self.last_id, name, description, priority)
        self.tasks_list.append(new_task)
        return new_task
    def get_all(self) -> list[Task]:
        return self.tasks_list
    
    def remove_task(self, task_id: int) -> bool:
        for i, task in enumerate(self.tasks_list):
            if task.id == task_id:
                self.tasks_list.pop(i)
                return True
        return False 
    
    def search(self, keyword: str) -> list[Task]:
        results = []
        for task in self.tasks_list:
            if keyword.lower() in task.name.lower():
                results.append(task)
        return results
    
    def save(self, file_name="tasks.csv") -> None:
        fields = ['id', 'name', 'description', 'priority']   
        with open(file_name, "w", encoding="utf-8", newline = "" ) as file:
            csvwriter = csv.writer(file) 
            csvwriter.writerow(fields)
            for task in self.tasks_list:
                row = [task.id, task.name, task.description, task.priority]
                csvwriter.writerow(row)
        with open("last_id.txt", "w", encoding="utf-8") as file:
            file.write(str(self.last_id))