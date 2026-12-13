class Task:
    def __init__(self, id: int, name: str, description: str, priority: str):
        self.id = id
        self.name = name
        self.description = description
        self.priority = self.normalize_priority(priority)

    def display(self) -> str:
        return f"{self.id} - name : {self.name} , description : {self.description} , priority : {self.priority}"

    @staticmethod
    def normalize_priority(value: str) -> str:
        allowed = ("High", "Medium", "Low")
        cleaned = value.strip().capitalize()
        if cleaned not in allowed:
            raise ValueError(f"invalid priority: {value}")
        return cleaned
