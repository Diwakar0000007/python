
class Task:
    
    def __init__(self, title, description, completed):
        self.title = title
        self.description = description
        self.completed = completed

    
    def mark_as_completed(self):
        self.completed = True  

    def update_description(self, new_description):
        self.description = new_description 
        return f"{self.title} - {self.description} - {self.completed}"


class ToDoList:
    def __init__(self):
        self.tasks = []  

    def add_task(self, task):
        self.tasks.append(task)  

    
    def update_task_description(self, task_title, new_description):
        for task in self.tasks:
            if task.title == task_title:
                task.update_description(new_description)  

    
    def mark_task_as_completed(self, task_title):
        for task in self.tasks:
            if task.title == task_title:
                task.mark_as_completed()  

    def delete_task(self, task_title):
        for task in self.tasks:
            if task.title == task_title:
                self.tasks.remove(task)  
                print(f"Task: {task_title} deleted successfully")
                return
        print(f"No task found with the title: {task_title}")

    
    def display_tasks(self):
        for task in self.tasks:
            completed_status = "✓" if task.completed else "✗"  
            print(f"{task.title} - {task.description} - {completed_status}")




def add_task(todo_list):
    title = input("Enter the title of the task: ")
    description = input("Enter the description of the task: ")
    completed = input("Enter the status of the task (Completed/Notcompleted): ")
    task = Task(title, description, completed == "Completed")
    todo_list.add_task(task)
    print(f"Task: {task.title} added successfully")

def update_task_description(todo_list):
    title = input("Enter the title of the task: ")
    new_description = input("Enter the new description of the task: ")
    todo_list.update_task_description(title, new_description)
    print(f"Task description of {title} updated successfully")

def mark_task_as_completed(todo_list):
    title = input("Enter the title of the task: ")
    todo_list.mark_task_as_completed(title)
    print(f"Task: {title} marked as completed successfully")

def delete_task(todo_list):
    title = input("Enter the title of the task: ")
    todo_list.delete_task(title)


def display_tasks(todo_list):
    todo_list.display_tasks()


def main():
    todo_list = ToDoList()  
    while True:
       
        print("\nTo-Do List Management System")
        print("=============================")
        print("1. Add Task")
        print("2. Update Task Description")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Display Tasks")
        print("6. Exit")
        
        
        option = int(input("\nEnter the option: \n"))
        
       
        if option == 1:
            add_task(todo_list)  
        elif option == 2:
            update_task_description(todo_list)  
        elif option == 3:
            mark_task_as_completed(todo_list)  
        elif option == 4:
            delete_task(todo_list)  
        elif option == 5:
            display_tasks(todo_list)  
        elif option == 6:
            print("Exiting the To-Do List Manager.")  
            break  
        else:
            print("Invalid Option, please try again.") 


if __name__ == "__main__":
    main()
