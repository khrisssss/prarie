##checking if the the following are installed and working correctly


# Check Python version
import sys #To get be able to use the command while not using the terminal
print('Python Version: ', sys.version)
print() # To add a space line

#check node.js version
import os #To check node version from python and not terminal
print('node.js version:', os.system('node -v'))
print()

#to check if firefox is installed
print('Firefox version:', os.system('firefox --version'))
print()

#to check if chrome is installed
print('chrome version:', os.system('google-chrome --version'))
print()
print()

# Test that 2 + 2 = 4 (To know if its working)
result = 2 + 2
print("Math test: 2 + 2 =", result)


