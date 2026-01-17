#step0

step1
python --version
python3 --version

these above commands are used to check if python is installed or not

if not installed in linux do->sudo apt upgrade then sudo apt install python3 -y

now python is installed

step2
now check if pip is installed or not-> pip --version or pip3 --version

if not installed then install pip or pip3 ,it is like npm which helps to install packages in python project 

if not installed do ->sudo apt install python3-pip -y

pip is tied to Python version

step3
now we need virtual environment(venv) ->but why?
if we dont have venv ,then bas ye hoga ki hum jo bhi packages install karenge woh globally honge but if we have venv then bas locally isi package ke liye install hoga
so we have to do sudo apt install python3-venv -y

step4->
now create a folder and open in vs code and open terminal and type there->
python3 -m venv venv(or can giver any name like myenv)->by this command in terminal we have created a venv folder in our project
now activate it by using this command->source venv(or myenv or whaevernameyou given above)/bin/activate in linux 
and in windows->mypracticeenv\Scripts\Activate.ps1

step5
now create files outside veenv folder with format like ->file_name.py and write python code there
and then to run this code ->do python3 file_name.py


from fastapi import FastAPI
from pydantic import BaseModel
#pydantic is for validation

app=FastAPI()

class User(BaseModel):
    name:str
    age:int

@app.get("/")
async def root():
    print("root home route")
    return {"name":"varun"}

@app.get("/users/{id}")
async def get_user(id: int):
    print("users with ID",id)
    return {"id": id }

@app.post("/users")
def create_user(user:User):
    return user

# equivalent to
# app.post("/users", (req, res) => {
#   res.json(req.body);
# });

# now if we make post request to http://127.0.0.1:8000/users
#case1: with json in body->
# {
#   "name":"vrun",
#   "age":23
# }
# then we will get this output
# {
#   "name":"vrun",
#   "age":23
# }
# case2:if we use this json in body
# {
#   "name":"vrun",
#   "age":23,
#   "class":"seod"
# }
# then also we will get this output,matlab hum body mei extra heezein de sakte hain
# {
#   "name":"vrun",
#   "age":23
# }
# case3:if we use this json in body,then yahin pr error aa jayega, allow hi nahi karega ye-># 422 Unprocessable Entity
# {
#   "name":"vrun",
#   "class":"seod"
# }

#project structure
# app/
#  ├── main.py        # entry (like index.js)
#  ├── routes/
#  ├── models/
#  ├── schemas/
#  ├── services/
#  ├── db/
#  └── auth/










    
