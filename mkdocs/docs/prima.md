## Prima

Checking if the the following are installed and working correctly

# Check Python version
```py
import sys #To get be able to use the command while not using the terminal
print('Python Version: ', sys.version)
print() # To add a space line
```

## Check node.js version
```py
import os #To check node version from python and not terminal
print('node.js version:', os.system('node -v'))
print()
```


## Check if firefox is installed
```py
print('Firefox version:', os.system('firefox --version'))
print()
```

## Check if chrome is installed
```py
print('chrome version:', os.system('google-chrome --version'))
print()
print()
```

## Test that 2 + 2 = 4 (To know if its working)
```py
result = 2 + 2
print("Math test: 2 + 2 =", result)
```


 ## How I Ran my Prima.py File

1. I created the file prima.py inside my MkDocs project. Then, I write the code in it.

2. To run this file from the terminal, I used this:

    ```bash
    python3 mkdocs/docs/prima.py
    ```

2. Running the file when you are already inside the correct folder. If your terminal is inside the {==docs==} folder, then simply run: 

    ```bash
    python3 prima.py
    ```