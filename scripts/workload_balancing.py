import pandas as pd

# -----------------------------------
# Sample Employee Workload Data
# -----------------------------------

employees = pd.DataFrame({
    "Employee": [
        "Alice",
        "Bob",
        "Charlie",
        "David",
        "Emma"
    ],
    "Current_Tasks": [
        5,
        2,
        8,
        3,
        6
    ]
})

print("\nCurrent Employee Workloads\n")
print(employees)

# -----------------------------------
# New Task
# -----------------------------------

new_task = {
    "Task": "Customer unable to complete payment",
    "Priority": "High"
}

print("\nNew Task")
print(new_task)

# -----------------------------------
# Find Employee with Minimum Workload
# -----------------------------------

selected_employee = employees.loc[
    employees["Current_Tasks"].idxmin()
]

print("\nAssigning Task To...\n")

print(f"Employee : {selected_employee['Employee']}")
print(f"Current Tasks : {selected_employee['Current_Tasks']}")
print(f"Priority : {new_task['Priority']}")

# -----------------------------------
# Update Workload
# -----------------------------------

employees.loc[
    employees["Employee"] == selected_employee["Employee"],
    "Current_Tasks"
] += 1

print("\nUpdated Employee Workloads\n")
print(employees)