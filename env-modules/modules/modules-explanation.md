# Modules in Python

*** Ensure you are within the modules folder when performing the steps

## Types of modules

- Built-in modules which are readily available, just import them in the code and use
- User defined modules which are created by application developers (for prpose of reusing the code throughout the application)
- Third-party modules created for speciific purposes viz. frameworks

### 1. Built-in modules

- Create a folder at <<git_project_folder>>\env-modules\modules and name it built-in-modules
- Create a file called test.ipynb inside that folder
- import math and list out the various functions available in math module using dir()
- One way of calling a function from built-in module is first importing the module like `import <<module_name>>` and then making the actual function call like `<<module_name>>.<<function_name>>(<<args>>)` 
- Alternatively we can write the import as `from <<module_name>> import <<function>>` and then call function like `<<function>>(<<args>>)`

### 2. User defined modules

- Create a folder at <<git_project_folder>>\env-modules\modules and name it user-defined-module
- As we are trying to understand the importance/ benefit of using modules we first try an example without modules. We create a file called without_module.py in the user-defined-module folder.
- Four basic math operations are implemented (addition, subtraction, multiplication and division) as well as a main method invoking these functions
- Next, we create 4 files, one for each mathematical operation and implement the respective functions in them. Also create main.py file in which the main method is implemented. The individual files can be considered as "modules" and need to be imported in the main.py file. This approach is reuable as they can be imported and invoked from any other file. Theres only logic and no harcoded values in the module files.
- For practice, code was shared with microservices for shopping app, this had to be split as modules.


https://adcbcareers.jobs.hr.cloud.sap/job/Abu-Dhabi-Senior-Analyst-Systems-Abu/733724322/?from=email&refid=15495283822&utm_source=J2WEmail&source=2&eid=134522-202607161207-22070967322&locale=en_US

### 3. Third-party modules
- Create a folder at <<git_project_folder>>\env-modules\modules and name it third-party-module
- Within it create app.py file containing http call to get the weather information of the city the user has input at the terminal
- In case the requests module is not installed, run `pip install requests` command at the terminal

## Guard Methods

If the file containing the main() method is imported by another file, this main() mehod will not run if we have a guard in place.

- Create a folder at <<git_project_folder>>\env-modules\modules and name it guard-method
- Create two files within it called main.py and calculator.py
- In calculator.py we implement the functionality to add two numbers and a print statement to indicate that the calculator module was loaded
- We also add a guard method in calculator.py stating that if module name is main (which is not so in this case, name is calculator) then the functionality to add two numbers will be called
- In the main.py we import the calculator module and write a print statement saying main execution has started
- The addition function will be invoked only when we run `python calculator.py` 
