Node.js	        Python
npm	            pip
package.json	pyproject.toml / requirements.txt
node_modules	site-packages
npm registry	PyPI

Python packages live on PyPI-> PyPI (Python Package Index)
http://pyPI.org Equivalent of: npm registry
Behind the scenes
pip → PyPI → downloads fastapi → installs in site-packages

when we install any package using pip like pip install package name
then it is stored in site-packages folder like node_modules,we can see that by doing npm show packagename


3 python versions are launched till now->python1 and 2 are deprected and python3 is used now
python 3 has many specific versions like 3.1 to 3.12 i think is latest and stable

famous IDEs for python
VS Code,PyCharm,Jupyter Notebooks

Jupyter Notebook
Not for backend APIs. Great for:

Data science

ML/AI coding

Prototyping logic

Not recommended for building a FastAPI service.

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
python3 -m venv venv->by this command in terminal we have created a venv folder in our project
now activate it by using this command->source venv/bin/activate

step5
now create files outside veenv folder with format like ->file_name.py and write python code there
and then to run this code ->do python3 file_name.py










