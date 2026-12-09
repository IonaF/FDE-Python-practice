# 🐍 Environment for Python Application Deployment

This project gives the 03 approaches for setting up a python environment for a application when it is to be deployed. Here we will only be focusing on running the project in our local machine.

## 1. Common approach for deploying python application

- Make a folder by running the following command in the terminal `mkdir common-python-application-env` 
- Create a file within it called app.py. We take a sample code from [Groq](https://console.groq.com/docs/overview) and put it in the app.py file
- Change the value of input on line 12
- add a .env file with the GROQ_API_KEY as this is required by the code in app.py (make sure to list this file in .gitignore)
