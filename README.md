<div align="center">
 
# 📝 To-Do List Manager
 
**A clean, dependency-free command-line app to organize your tasks — with priorities, search, and automatic saving.**
 
![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![Interface](https://img.shields.io/badge/interface-CLI-blue)
![Storage](https://img.shields.io/badge/storage-CSV-orange)
 
</div>
 
---
 
## ✨ Features
 
- ➕ **Add tasks** with a name, a description, and a priority (`High`, `Medium`, `Low`)
- 🗑️ **Delete tasks** by ID
- 📋 **View all tasks** in a tidy, readable list
- 🔍 **Search tasks** by name (case-insensitive, partial matches work)
- 💾 **Automatic saving**: your tasks are stored in a CSV file and reloaded on the next launch
- 🔢 **Stable IDs**: IDs are never reused, even after deleting tasks
- 🛡️ **Forgiving input**: empty names are rejected, priorities are normalized (`high`, `HIGH`, and ` High ` all work), and invalid entries simply ask again instead of crashing
- 🚪 **Safe exit**: `Ctrl+C` or `Ctrl+D` closes the app gracefully and still saves your work
 
---
 
## 🚀 Getting Started
 
### Requirements
 
- **Python 3.9 or newer** (no third-party packages needed)
 
### Installation
 
```bash
git clone https://github.com/komeilmahdavi/todo-list-manager.git
cd todo-list-manager
```
 
### Run
 
```bash
python main.py
```
 
> On some systems you may need to use `python3 main.py` instead.
 
---
 
## 🎬 Example Session
 
```text
===== To-do list management system =====
1- add task
2- delete task
3- show all tasks
4- search task
5- exit
enter number(1-5): 1
enter name for task: Finish homework
description: Linear algebra chapter 4
Priority options: High, Medium, Low
enter priority: high
add (1- name: Finish homework, description: Linear algebra chapter 4, priority: High) =>successfully
 
enter number(1-5): 3
==============================
1- name: Finish homework, description: Linear algebra chapter 4, priority: High
==============================
 
enter number(1-5): 4
search by name :home
==============================
1- name: Finish homework, description: Linear algebra chapter 4, priority: High
==============================
```
 
---
 
## 🧭 How to Use
 
| Option | Action | What it does |
| :----: | ------ | ------------ |
| `1` | Add task | Asks for a name, description, and priority, then saves the task with a new unique ID |
| `2` | Delete task | Removes the task with the ID you enter |
| `3` | Show all tasks | Prints every task in the list |
| `4` | Search task | Finds tasks whose name contains your search text |
| `5` | Exit | Saves everything and quits |
 
---
 
## 🗂️ Project Structure
 
```text
.
├── main.py        # Command-line interface: menu, prompts, and user interaction
├── todo_list.py   # ToDoList class: add, remove, search, save, and load logic
└── task.py        # Task class: a single task and priority validation
```
 
The project keeps the **user interface** (`main.py`) separate from the **application logic** (`todo_list.py`, `task.py`). This makes the code easier to read, test, and extend.
 
---
 
## 💾 How Your Data Is Saved
 
When you exit, the app creates two small files in the folder where you ran it:
 
| File | Purpose |
| ---- | ------- |
| `tasks.csv` | Stores all tasks (`id`, `name`, `description`, `priority`) |
| `last_id.txt` | Remembers the highest ID ever used, so IDs are never reused |
 
On the next launch, the app loads them automatically. Corrupted rows and duplicate IDs in the CSV are skipped safely instead of crashing the program.
 
> 💡 You can open `tasks.csv` in Excel, Google Sheets, or any text editor.
 
---
 
## 🛠️ Technical Highlights
 
- Object-oriented design with two focused classes (`Task` and `ToDoList`)
- Type hints throughout the code
- Input validation and normalization in one place (`Task.normalize_priority`)
- Defensive CSV loading that tolerates missing files, bad rows, and duplicate IDs
- Menu dispatch with a dictionary instead of a long `if/elif` chain
 
---
 
## 🗺️ Ideas for the Future
 
- [ ] Mark tasks as completed
- [ ] Edit existing tasks
- [ ] Add due dates
- [ ] Sort and filter by priority
- [ ] Unit tests with `pytest`
- [ ] Colorful terminal output
 
---
 
## 🤝 Contributing
 
Suggestions and improvements are welcome! Feel free to open an issue or submit a pull request.
 
---
 
## 📄 License
 
This project is open for learning and personal use. Add a license of your choice (for example, [MIT](https://choosealicense.com/licenses/mit/)) if you want others to reuse it.
 
---
 
<div align="center">
 
Made with ❤️ and Python — my first GitHub project!
 
⭐ If you like it, consider giving it a star.
 
</div>
 