import sys

def display_menu():
    
    print("      TASK MANAGER     ")
  
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")
    

def view_tasks(tasks):
   
    print("\n--- YOUR TASKS ---")
    if not tasks:
        print("Your to-do list is empty!")
        return
   
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. [ ] {task}")

def add_task(tasks):
   
    print("\n--- ADD TASK ---")
    new_task = input("Enter the task description: ").strip()
    
    if new_task:
        tasks.append(new_task)
        print(f"Success: '{new_task}' has been added.")
    else:
        print("Error: Task description cannot be empty.")

def delete_task(tasks):
   
    print("\n--- DELETE TASK ---")
    if not tasks:
        print("No tasks available to delete.")
        return
        
    view_tasks(tasks)
    print("-" * 18)
    
    try:
        choice = input("Enter the number of the task to delete: ").strip()
        task_num = int(choice)
        
        if 1 <= task_num <= len(tasks):
           
            removed_task = tasks.pop(task_num - 1)
            print(f"Success: '{removed_task}' has been deleted.")
        else:
            print(f"Error: Please enter a number between 1 and {len(tasks)}.")
            
    except ValueError:
        print("Error: Invalid input. Please enter a valid task number.")

def main():
   
    tasks = []
    
    while True:
        display_menu()
        choice = input("Choose an option (1-4): ").strip()
        
        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            print("\nGoodbye! Thanks for staying organized.")
            sys.exit(0)
        else:
            print("\nInvalid choice. Please select a number from 1 to 4.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
      
        print("\n\nProgram interrupted. Goodbye!")
        sys.exit(0)