a=10
b=20
print("A>B") if a>b else print("A=B") if a==b else print("A<B")

marks=[45, 98,12,54,36]
for index,mark in enumerate(marks):
    print(f"{index+1} student got {mark} marks")

for index,mark in enumerate(marks,start=1):
    print(index)
'''
virtual environment
create   python -m venv myenv(this is the name of your env)
how to activate in mac use source myenv/bin/activate
in windows use myenv\Scripts\activate.bat  in cmd and in powershell activate.ps1
touch to create a file

pip freeze    it gives list of all packages installed in that env
pip freeze > requirements.txt makes a file of these
pip install -r reqiurements.txt
'''