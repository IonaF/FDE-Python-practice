# 🐍 Environment for Python Application Deployment

This project gives the 03 approaches for setting up a python environment for a application when it is to be deployed. Here we will only be focusing on running the project in our local machine.

## 1. Common approach for deploying python application

- Make a folder by running the following command in the terminal `mkdir common-python-application-env` 
- Create a file within it called app.py. We take a sample code from [Groq](https://console.groq.com/docs/overview) and put it in the app.py file
- Change the value of input on line 12
- add a .env file with the GROQ_API_KEY as this is required by the code in app.py (make sure to list this file in .gitignore)
- add the following two lines so that we can actually obtain the api key from the .env file  
    `from dotenv import load_dotenv`  
    `load_dotenv()`
- we need to then install the dependencies using pip. we donot need to install os as it is prepackaged with python, for the remaining two dependencies we run `pip install openai python-dotenv`. Alternatively the dependencies can be listed out line-by-line in a requirements.txt file and then installed by running `pip install -r requirements.txt`
- to execute the program we run `python app.py`

## 2. Virtual environment approach for deploying python application

##### Brief explanation: 

See image Day 28 - Image 9
Suppose we have 2 applications deployed on a server, one for fashion and the other for mobiles both developed in python, we will face the following challenges:
- Version conflicts
- Memory management
- Patch management, environment conflicts
- OS level conflict issues

To overcome these challenges, the solution is to create a separate environment for each application on the server. Any dependencies installed will be applicable only for that environment. This is called virtual environment
See image Day 28 - Image 10

##### Steps:
*** Ensure your terminal is of Git Bash profile as the commands are for linux/mac os
- In Git Bash terminal type `cd env-modules/envs`
- Make a folder by running the following command in the terminal `mkdir virtual-env-python-approach`
- Copy the app.py, .env, and requirements.txt files from common-python-application-env folder
- Navigate to newly created folder in Git Bash terminal `cd virtual-env-python-approach` 
- To create the virtual environment we run `python -m venv myenv`
- To activate the virtual environment we run the following command `source myenv/Scripts/activate`
- We then install the dependencies by running `pip install -r requirements.txt`
- To run the application use `python app.py`
- To list out the name of active virtual environments run `echo $Virtual_env`
- Finally to deactivate the virtual environment run `deactivate`

## 3. uv approach for deploying python application
*** Ensure your terminal is of Git Bash profile as the commands are for linux/mac os
- Go back to the envs folder `cd ..`
- Make a folder by running the following command in the terminal `mkdir uv-env-python-approach`
- Navigate into the folder by running `cd uv-env-python-approach`
- To install uv itself we need to run `python -m pip install uv`
- We can check for the installed version by running `uv --version`
- To initialize project we run `uv init`, series of files/folders will be created specifically the pyproject.toml file
- Take the code from the app.py file and paste it in the __init__.py file within the src\uv_en_python_approach folder
- Also create the .env file with the groq api key
- To add the dependencies we run `uv add openai python-dotenv`, Alternatively you can also create the requirements.txt file and install the dependencies listed therein by `uv pip install -r requirements.txt`
- We then go to the main program by running `cd src/uv_env_python_approach` and run the program with the command `python __init__.py`
*** to sync an existing project with uv, say for example we want to sync virtual-env-python-approach, we navigate to that folder and run `uv sync`
*** you will also notice that uv lock has been enabled automatically to ensure that the installed packages never get automatically upgraded until you upgrade uv itself
