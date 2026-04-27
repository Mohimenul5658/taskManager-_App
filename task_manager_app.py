class TaskManagerApp:
    def __init__(self):
        self.tasks = []

    def addTask(self):

        title = input("Enter Title: ")
        description = input("Enter Description: ")
        while True:
            priority = input("Enter Priority (High/Medium/Low): ").capitalize()
            if priority in ["High", "Medium", "Low"]:
             break
            else:
                print("Invalid priority!")

        task = {
            "title": title,
            "description": description,
            "priority": priority,
            "completed": False
        }

        self.tasks.append(task)
        print(f"task '{task}' added successfully.")

    def viewTasks(self):
         if not self.tasks:
              print("No Tasks Found!") 
              return
         for i, task in enumerate(self.tasks, start=1):
            priority = task.get("priority", "No Priority")
            print(f"{i}. {task['title']} - {task['description']} [{task['priority']} Priority]")
            print()   

    def deleteTasks(self):
        self.viewTasks()
        
        try: 
             num = int(input("Enter task number to delete:"))
             if 1 <= num <= len(self.tasks):
                delete = self.tasks.pop(num - 1)
                print(f"task '{delete['title']}' deleted.")
             else:
                print("Invalid task number.")

        except ValueError:
             print("please enter a valid number!!")


    def updatePriority(self):
        self.viewTasks()
        try:
                 num = int(input("Enter task number to update:"))
                 if 1<= num <= len(self.tasks):
                  
                  while True:
                         priority = input("Enter new priority High/Medium/Low:").capitalize()
                         if priority in ["High", "Medium", "Low"]:
                            self.tasks[num - 1]["priority"]= priority
                            print("task priority updated successfully.")
                            break
                         else:
                            print("Invalid priority. Please enter High, Medium or Low.")

                 else:
                  print("Invalid Task Number.")            

        except ValueError:
            print("Please enter a valid number!")
            
            
if __name__ == "__main__":
            app = TaskManagerApp()
             
            while True:
                 print("==== Task Manager ====")
                 print("1. Add Task")
                 print("2. view Task")
                 print("3. Delete Task")
                 print("4. Update task Priority")
                 print("5. Exit")

                 choice = input("Enter your choice: ")

                 if choice == "1":
                     app.addTask()
                 elif choice == "2":
                     app.viewTasks()
                 elif choice == "3":
                     app.deleteTasks()
                 elif choice == "4":
                     app.updatePriority()
                 elif choice == "5":
                    print("Exiting Task Manager. GoodBye!")
                    break
                 else:
                     print("Invalid choice. Please try again.")
