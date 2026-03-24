class Task:
    def __init__(self, name, execution_time, deadline):
        self.name = name
        self.execution_time = execution_time
        self.deadline = deadline


def edf_scheduling(tasks):
    # Sort tasks according to earliest deadline
    tasks.sort(key=lambda task: task.deadline)

    current_time = 0
    print("\nTask Execution Order using EDF Scheduling:\n")

    for task in tasks:
        start_time = current_time
        finish_time = current_time + task.execution_time

        print(f"Task {task.name}: Start Time = {start_time}, Finish Time = {finish_time}, Deadline = {task.deadline}")

        if finish_time > task.deadline:
            print(f"--> Task {task.name} missed its deadline!")

        current_time = finish_time


def main():
    n = int(input("Enter number of tasks: "))
    tasks = []

    for i in range(n):
        print(f"\nEnter details for Task {i+1}:")
        name = input("Task Name: ")
        execution_time = int(input("Execution Time: "))
        deadline = int(input("Deadline: "))

        tasks.append(Task(name, execution_time, deadline))

    edf_scheduling(tasks)


# Correct main check
if __name__ == "__main__":
    main()