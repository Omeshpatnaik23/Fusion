import json
import os
import datetime

# Todo list file
TODO_FILE = "fusion_todo.json"

def load_todos():
    """Load todo items from file"""
    if os.path.exists(TODO_FILE):
        try:
            with open(TODO_FILE, 'r') as f:
                return json.load(f)
        except:
            return []
    return []

def save_todos(todos):
    """Save todo items to file"""
    with open(TODO_FILE, 'w') as f:
        json.dump(todos, f)

def add_todo(task, priority="medium"):
    """Add a task to the todo list
    
    Args:
        task: Task description
        priority: Priority level (low, medium, high)
    
    Returns:
        Confirmation message
    """
    try:
        # Validate priority
        if priority.lower() not in ["low", "medium", "high"]:
            priority = "medium"
        
        # Load existing todos
        todos = load_todos()
        
        # Add new todo
        todo = {
            "task": task,
            "priority": priority.lower(),
            "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "completed": False
        }
        todos.append(todo)
        
        # Save todos
        save_todos(todos)
        
        return f"I've added '{task}' to your todo list with {priority} priority."
    except Exception as e:
        return f"Failed to add todo: {str(e)}"

def complete_todo(task_index):
    """Mark a todo item as completed
    
    Args:
        task_index: Index of the task (1-based)
    
    Returns:
        Confirmation message
    """
    try:
        # Convert to 0-based index
        index = int(task_index) - 1
        
        # Load todos
        todos = load_todos()
        
        if not todos:
            return "Your todo list is empty."
        
        if index < 0 or index >= len(todos):
            return f"Invalid task number. Please specify a number between 1 and {len(todos)}."
        
        # Mark as completed
        todos[index]["completed"] = True
        
        # Save todos
        save_todos(todos)
        
        return f"Marked '{todos[index]['task']}' as completed."
    except ValueError:
        return "Please provide a valid task number."
    except Exception as e:
        return f"Failed to complete todo: {str(e)}"

def get_todos():
    """Get all todo items
    
    Returns:
        String with todo information
    """
    try:
        # Load todos
        todos = load_todos()
        
        if not todos:
            return "Your todo list is empty."
        
        # Separate active and completed todos
        active = [t for t in todos if not t.get("completed", False)]
        completed = [t for t in todos if t.get("completed", False)]
        
        result = "Your todo list:\n\n"
        
        # Show active todos first, grouped by priority
        if active:
            result += "Active tasks:\n"
            
            # High priority
            high_priority = [t for t in active if t.get("priority") == "high"]
            if high_priority:
                result += "\nHigh Priority:\n"
                for i, todo in enumerate(high_priority):
                    idx = todos.index(todo) + 1
                    result += f"{idx}. {todo['task']}\n"
            
            # Medium priority
            medium_priority = [t for t in active if t.get("priority") == "medium"]
            if medium_priority:
                result += "\nMedium Priority:\n"
                for i, todo in enumerate(medium_priority):
                    idx = todos.index(todo) + 1
                    result += f"{idx}. {todo['task']}\n"
            
            # Low priority
            low_priority = [t for t in active if t.get("priority") == "low"]
            if low_priority:
                result += "\nLow Priority:\n"
                for i, todo in enumerate(low_priority):
                    idx = todos.index(todo) + 1
                    result += f"{idx}. {todo['task']}\n"
        
        # Show completed todos
        if completed:
            result += "\nCompleted tasks:\n"
            for i, todo in enumerate(completed):
                idx = todos.index(todo) + 1
                result += f"{idx}. {todo['task']} ✓\n"
        
        return result
    except Exception as e:
        return f"Failed to get todos: {str(e)}"