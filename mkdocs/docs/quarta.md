# <span style="color:#4CAF50;">Explanation</span>

This page explains how the project works, including the JSON file and the Python script that creates random groups of students.

---

## <span style="color:#2196F3;">📁 Project Structure</span>

prarie/  
├─ students.json  
│   
└─ quarta.py




My project split in two folders :  

- ==JavaScript==  students.json  the data folder where i store the data of the students  
- ==Python== quarta.py the script folder to store the python code   




=== "javascript"

    ```js

    {
    "students": [
    "Asma",
    "Ines",
    "Charlie",
    "David",
    "Emma",
    "Khris",
    "Sophie",
    "Liam"
     ]
    }



    ```




=== "python"

    ```py
    import json          # This loads the json module, which allows Python to read and work with JSON files.
    import random        # This loads the random module, which allows us to do random operations, like shuffling a list.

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

    ```







---

## <span style="color:#FF9800;">JSON File Explanation</span>

??? info "Click to expand the JSON explanation"
    ### <span style="color:#4CAF50;">students.json</span>

    ```json
    {
        "students": [
            "Asma",
            "Ines",
            "Charlie",
            "David",
            "Emma",
            "Khris",
            "Sophie",
            "Liam"
        ]
    }
    ```

    ###  Explanation

    - The outer `{ ... }` defines a **JSON object**.
    - `"students"` is a **key** (a name that represents some data).
    - The value of `"students"` is a **list of names** inside `[ "Asma","Ines,charlie.....]`.
    - Each name is a **string** (text in quotes).

    ###  How Python reads this file

    When Python reads this JSON:

    - the whole JSON object becomes a **dictionary**
    - `"students"` becomes a **dictionary key**
    - the list of names becomes the **value**

    So:

    ```python
    data = {
        "students": ["Asma", "Ines", "Charlie", ...]
    }
    ```

    And:

    ```python
    learners = data["students"]
    ```

    gives access to the **list of student names**.

---

## <span style="color:#FF5722;">Python Script Explanation</span>

??? info "Click to expand the Python explanation"
    ### <span style="color:#E91E63;">quarta.py</span>

    ```python
    import json          # Allows Python to read JSON files.
    import random        # Allows us to shuffle (mix) the list randomly.

    # Read the JSON file
    with open("../data/students.json", "r") as f:   # Open the JSON file in read mode ("r")
        data = json.load(f)                         # Convert the JSON content into a Python dictionary
        learners = data["students"]                 # Get the list of students using the key "students"

    # Choose the group size
    k = 2                                           # This is the number of people per group. You can change this value.

    # Shuffle the list
    shuffled = learners[:]                          # Make a copy of the original list so we don't modify it directly
    random.shuffle(shuffled)                        # Mix the names in the copied list in a random order

    # Create groups
    result = []                                     # Create an empty list that will store all the groups

    for i in range(0, len(shuffled), k):            # Loop from 0 to the length of the list, moving k steps each time
        group = shuffled[i:i+k]                     # Take a slice of k names starting at index i
        result.append(group)                        # Add this group (a small list) to the result list

    # Display the result
    print(result)                                   # Print the final list of groups in the terminal
    ```

    ###  Line‑by‑line Explanation

    #### **Imports**
    - `import json`  
      Loads the JSON module so Python can read JSON files.

    - `import random`  
      Loads the random module so we can shuffle lists.

    #### **Reading the JSON file**
    - `open("../data/students.json", "r")`  
      Opens the file in **read mode**.

      - `..` → go up one folder  
      - `data/students.json` → enter the data folder and open the file  

    - `json.load(f)`  
      Converts the JSON text into a **Python dictionary**.

    - `learners = data["students"]`  
      Accesses the **value** of the key `"students"` → the list of names.

    #### **Group size**
    - `k = 2`  
      Means each group will contain **2 students**.

    #### **Shuffling**
    - `shuffled = learners[:]`  
      Makes a **copy** of the list.

    - `random.shuffle(shuffled)`  
      Randomly rearranges the names.

    #### **Creating groups**
    - `result = []`  
      Empty list that will store all groups.

    - `for i in range(0, len(shuffled), k):`  
      Loops through the list in steps of `k`.

      Example: if `k = 2` and 8 students → `i = 0, 2, 4, 6`.

    - `group = shuffled[i:i+k]`  
      Takes a slice of `k` names.

    - `result.append(group)`  
      Adds the group to the result list.

    #### **Printing**
    - `print(result)`  
      Shows the final list of groups.

    Example output:

    ```python
    [['Emma', 'Bob'], ['Gina', 'Alice'], ['Hugo', 'Farid'], ['David', 'Chloé']]
    ```

---

## <span style="color:#9C27B0;">Summary of the Program</span>

- Reads the student names from `students.json`
- Stores the list in the variable `learners`
- Chooses a group size with `k`
- Copies and shuffles the list
- Splits the shuffled list into groups
- Prints the final groups

---


