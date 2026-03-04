# Tour-guide-agent

This Agent is a Tour Guide Agent that helps users plan their trips by providing information about  attractions and activities It can also assist with transportation and accommodation guidance.



# Requirements 
python -> 3.8 or later 

#### install python 

1) download python from from [here] https:www.python.org/downloads
2) install pip from [here] https://pip.pypa.io/en/stable/installation/
3) install virtualenv using pip install virtualenv and activate it 
4) install fastapi,crewai


# How to run
1) clone the repo
2) cd into the repo
3) run the following command
```bash
python -m venv venv
```
4) activate the virtual environment
```bash
source venv/bin/activate
```
5) install the requirements
```bash
pip install -r requirements.txt
```
6) run the following command
```bash
python main.py
```

### Installation 

```bash
pip install -r requirements.txt
``` 

### Setup Environment Variables 
```bash
pip .evn.example .env 
```
Setup your environment variable in .env  file. like OPENAI_API_KEY value 


run the server using :
    ```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
=======
<img width="1285" height="683" alt="1" src="https://github.com/user-attachments/assets/bacb4229-e696-4940-9969-7b1c7d5cd74a" />

