def main():
    tasks = []

    while True:
        print("\n1. List tasks")
        print("2. Add task")
        print("3. Delete task")
        print("4. Exit")

        choice = input("Your choice: ")

        if choice == "1":
            if not tasks:
                print("No tasks yet!")
            
            else:
                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task}")
        
        elif choice == "2":
            task = input("Enter your task: ")
            tasks.append(task)
            print("Task added!")
        
        elif choice == "3":
            if not tasks:
                print("No tasks yet!")
                            
            else:
                try:
                    number = int(input("Task number: "))
                
                except ValueError:
                    print("Invalid value!")
                    continue

                if number < 1 or number > len(tasks):
                    print("No task with that number!")
                    continue
                    
                removed = tasks.pop(number - 1)
                print(f"Deleted: {removed}")
        
        elif choice == "4":
            print("Goodbye!")
            break
        
        else:
            print("Invalid value!")

if __name__ == "__main__":
    main()