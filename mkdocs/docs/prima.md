## Prima

Verifies that Pthon, Node.js Firefox, Chrome are installed and working correctly from python VSCode 


##Checking the 

#### Check Python version
```py
import sys #To get be able to use the command while not using the terminal
print('Python Version: ', sys.version)
print() # To add a space line for the result and make it clean to read 
```


!!! note 
    ==sys.version== prints the full Python version + build info.  
    This confirms that Python is installed and that the interpreter running your script is the one you expect.

    

#### Check node.js version
```py
import os #To check node version from python and not terminal
print('node.js version:', os.system('node -v'))
print()
```
 
!!! note
    os.system('node -v') runs the terminal command inside Python.
    If Node.js  is installed, it prints something like v18.17.0.



#### Check if firefox is installed
```py
print('Firefox version:', os.system('firefox --version'))
print()
```

!!! note
    If Firefox is installed, the version appears in the terminal output.  
    The number printed by Python is the exit code (0 = success).



#### Check if chrome is installed
```py
print('chrome version:', os.system('google-chrome --version'))
print()
print()
```
!!! note
    On some systems the command may be ==google-chrome-stable==




#### Test that 2 + 2 = 4 (To know if its working)
```py
result = 2 + 2
print("Math test: 2 + 2 =", result)
```

!!!note 
    This confirms that Python is executing normally.


#### How I Ran my Prima.py File

1. I created the file prima.py inside my Prairie. Then, I write the code in it.

2. Open your terminal and write :

    ```bash
    ls
    ```
    ```bash
    cd prarie
    ```
    ```bash
    ls
    ```
    ```bash
    cd exercises 
    ```


3. Once you are inside the folder like this ==khris@khris-ThinkPad-P15s-Gen-2i:~/prarie/exercises$==.



4. Run the file when you are already inside the correct folder. If your terminal is inside the {==exercises==} folder, then simply run: 

    ```bash
    python3 prima.py
    ```
5. After running this file you should see the output like this :

```py
Python Version:  3.12.3 (main, Nov  6 2025, 13:44:16) [GCC 13.3.0]

v24.12.0
node.js version: 0

Mozilla Firefox 146.0.1
Firefox version: 0

Google Chrome 143.0.7499.169 
chrome version: 0


Math test: 2 + 2 = 4
```
