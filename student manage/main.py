from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import random
import string
import json

class Student(BaseModel):
    name: str
    marks: int
    
    
class Del(BaseModel):
    name: str

    
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],  # your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



def take_studentid():

    print("Function started")

    with open("student.json", "r") as file:
        students = json.load(file)

    print("Students loaded:", students)

    def check_fun(gen_id):
        print("Checking ID:", gen_id)
        for i in students:
            print("Comparing with:", i["id"])
            if i["id"] == gen_id:
                print("Match found!")
                return 1
        print("No match found")
        return 0

    attempt = 0

    while True:
        attempt += 1
        print("Attempt number:", attempt)

        random_id = ''.join(random.choices(
            string.ascii_letters + string.digits, k=8
        ))

        print("Generated ID:", random_id)

        check_count = check_fun(random_id)

        print("Check result:", check_count)

        if check_count == 0:
            print("Unique ID found. Stopping loop.")
            return random_id
        
     
    
         

@app.get("/student")
def view_students():
    with open("student.json" , "r") as file:
     students = json.load(file)
    return students

@app.get("/student/{studentname}")
def view_searchedstudents(studentname: str):
    with open("student.json" , "r") as file:
     students = json.load(file)
     serach_name = studentname
     for i in students:
        if i["name"].lower() == serach_name:
            return i     

@app.post("/add-student")
def add_Student(student: Student):
    
    with open("student.json" , "r") as file:
     students = json.load(file)
    student_Id = take_studentid()
    newStudent_dic = {
        "id": student_Id,
        "name": student.name,
        "marks": student.marks
    }
    students.append(newStudent_dic)
    with open("student.json", "w") as file:
     json.dump(students, file)
    return {"message":"Student added successfully"}

@app.put("/update-student")
def update_marks(student: Student):
    with open("student.json" , "r") as file:
     students = json.load(file)
    new_marks = student.marks 
    check_name = student.name
    for i in students:
        if i["name"].lower() ==  check_name.lower():
            i["marks"] = new_marks
            with open("student.json", "w") as file:
             json.dump(students, file)
            return{"message":"marks updated"}
    return{"message":"Student name not found"}    
    

@app.delete("/remove-student")
def Delete_Student(student: Del):
    with open("student.json" , "r") as file:
     students = json.load(file)
    student_name = student.name
    for index, i in enumerate(students):
        if i["name"].lower() == student_name.lower():
            print(students[index])
            del students[index]
            with open("student.json", "w") as file:
               json.dump(students, file)
            return {"message": "Student removed from database."}
    return {"message" : "Student name not found in database"}

@app.get("/test")
def test():
    return {"status": "working"}