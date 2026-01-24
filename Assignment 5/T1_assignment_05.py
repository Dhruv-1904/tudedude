std_marks={
    "dhruv" :85,
    "ankit" :90,
    "dev" :78,
    "tanay" :88,
    "dhaval" :74
}

name = input("Enter the name of studet:")
if name in std_marks:
    print(f"{name} has scored {std_marks[name]} marks.")

else:
    print(f"{name} is not found in the records.")
    