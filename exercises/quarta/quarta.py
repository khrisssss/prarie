# Simple example with detailed explanations for beginners

import json
import random
import os

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))
json_path = os.path.join(script_dir, 'students.json')

# Read the json file
with open(json_path, 'r') as f:  # this is to open the json file and 'r' read it
    data = json.load(f)
    students = data['students']

print(f"There are {len(students)} students: {students}")
print()

# Add a new student
print("Adding a new student: Julia and Jack")
students.append("Julia")
students.append("Jack")
print(f"Now we have {len(students)} students: {students}")
print()

# Remove a student
print("Removing student: Charlie")
students.remove("Charlie")
print(f"Now we have {len(students)} students: {students}")
print()
