from todo_list import ToDoList

def main():
    actions = {
        "1": add_new_task,
        "2": delete_task,
        "3": show_all,
        "4": search_task
    }
    todo = ToDoList()
    try:
        while True:
            print_menu()
            choice = input(f"enter number(1-{len(actions)+1}): ").strip()
            if choice == "5":
                print("Goodbye")
                break
            action = actions.get(choice)
            if action is None:
                print(f"please choose betwen 1 and {len(actions)+1}")
                continue
            action(todo)
    except KeyboardInterrupt:
        pass
    finally:
        print("\n****Goodby****")
    
def print_menu() -> None:
    print("===== To-do list management system =====")
    print("1- add task")
    print("2- dalate task")
    print("3- show all tasks")
    print("4- search task")
    print("5- exit")

def add_new_task(todo: ToDoList) -> None:
    name = input("enter name for task: ").strip()
    description = input("description: ")
    while True:
        print("Priority options: High, Medium, Low")
        priority = input("enter priority: ")
        try:
            todo.add_task(name, description, priority)
            print("add tasks successfully")
            break
        except ValueError:
            print("error!! Priority options: High, Medium, Low")

def delete_task(todo: ToDoList) -> None:
    task_id = input("task id to delete: ").strip()
    if not task_id.isdigit() or int(task_id)<1:
        print("error:please enter possetive number,for example 2") 
        return
    if todo.remove_task(int(task_id)):
        print("Successfully deleted")
    else:
        print("The ID does not exist.")   

def show_all(todo: ToDoList) -> None:
    tasks = todo.get_all()
    if tasks:
        for task in tasks:
            print("=" * 30)
            print(task.display())
        print("=" * 30)
    else:
        print("tasks list is empty choose 1 to add one")

def search_task(todo: ToDoList) -> None:
    name = input("search by name :").strip()
    if not name:
        print("search text cannot be empty")
        return
    result = todo.search(name)
    if not result:    
        print(f"no task found with name {name}.")
        return
    for task in result:
        print("=" * 30)
        print(task.display())
    print("=" * 30)

if __name__=="__main__":
    main()