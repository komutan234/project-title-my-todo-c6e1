{
  "language": "Python",
  "filename": "todo_app.py",
  "code": """
# Import necessary libraries
import sqlite3

# Connect to the SQLite database (create if not exists)
conn = sqlite3.connect('todo.db')
cursor = conn.cursor()

# Create a table for storing tasks
cursor.execute('''
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE
)
''')

# Function to add a new task
def add_task(title, description):
    cursor.execute("INSERT INTO tasks (title, description) VALUES (?, ?)", (title, description))
    conn.commit()

# Function to get all tasks
def get_all_tasks():
    cursor.execute("SELECT * FROM tasks")
    return cursor.fetchall()

# Function to complete a task
def complete_task(task_id):
    cursor.execute("UPDATE tasks SET completed = TRUE WHERE id = ?", (task_id,))
    conn.commit()

# Function to delete a task
def delete_task(task_id):
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()

# Example usage
add_task("Buy groceries", "List all groceries to buy.")
add_task("Read a book", "Choose a book to read.")

# List all tasks
tasks = get_all_tasks()
for task in tasks:
    print(f"ID: {task[0]}, Title: {task[1]}, Description: {task[2]}, Completed: {task[3]}")

# Complete a task
complete_task(1)

# Delete a task
delete_task(2)
```

**Note:** The provided code snippet includes a simple task management tool using Python, SQLite for data storage, and functions to add, retrieve, complete, and delete tasks. The "extra_files" field is left empty in the JSON object.
