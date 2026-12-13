class Task:
    def __init__(self,id,name:str,description:str,priority:str):
        self.id=id
        self.name=name
        self.description=description
        self.priority=priority

    def display(self):
            return f"{self.id} - name : {self.name} , description : {self.description} , \
priority : {self.priority}"

test1=Task(1,"مطالعه","study book","A++")
print(test1.display())