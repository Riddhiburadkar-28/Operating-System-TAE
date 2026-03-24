
import math
n = int(input("Enter number of tasks: "))
tasks = []
for i in range(n):
    name = input("Task Name: ")
    c = int(input("Execution Time: "))
    p = int(input("Period: "))
    tasks.append([name, c, p])
tasks.sort(key=lambda x: x[2])
h = tasks[0][2]
for t in tasks[1:]:
    h = h * t[2] // math.gcd(h, t[2])

rem = {t[0]: 0 for t in tasks}
next_release = {t[0]: 0 for t in tasks}

print("\nRMS Schedule:\n")

for time in range(h):
    for name, c, p in tasks:
        if time == next_release[name]:
            rem[name] += c
            next_release[name] += p

    run = "Idle"
    for name, c, p in tasks:
        if rem[name] > 0:
            run = name
            rem[name] -= 1
            break

    print(f"Time {time} to {time+1}: {run}")