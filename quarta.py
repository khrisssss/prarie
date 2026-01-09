import json          # Allows Python to read JSON files
import random        # Allows us to shuffle (mix) the list randomly

# Read the JSON file
with open("learners.json", "r") as f:   # Open the file in read mode
    data = json.load(f)                 # Convert JSON into a Python dictionary
    learners = data["students"]         # Get the list of students using the key "students"

# Choose the group size
k = 2                                   # You can change this number

# Shuffle the list
shuffled = learners[:]                  # Make a copy of the list
random.shuffle(shuffled)                # Mix the names randomly

# Create groups
result = []                             # This will store all the groups
for i in range(0, len(shuffled), k):    # Loop through the list in steps of k
    group = shuffled[i:i+k]             # Take k names at a time
    result.append(group)                # Add the group to the result list

# Display the result
print(result)                           # Print the final list of groups
