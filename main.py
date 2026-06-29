from fastapi import FastAPI
from typing import Optional

app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

@app.get("/courses")
def get_courses():
    print("Lấy danh sách khóa học!")

    return {
        "message": "Lấy danh sách khóa học thành công!",
        "data": courses
    }

@app.get("/courses/search")
def get_search(
    mode: str = None, 
    category: str = None
):
    list_a = []
    list_b = []

    if mode == None and category == None:
            return courses
    
    for course in courses:
        
        if course["mode"] == mode and course["category"] == category:
            list_a.append(course)
        elif course["mode"] == mode:
            list_b.append(course)
        elif course["category"] == category:
            list_b.append(course)
    if mode != None and category != None:
        if list_a:
            return list_a
        else:
            return {
                "message": "Khong tim thay"
            }
    if list_b:
        return list_b
    else:
        return {
            "message": "Khong tim thay"
        }
    
@app.get("/courses/{course_id}")
def get_course_by_id(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return course
    
    return {
        "message": "Không tìm thấy khóa học"
    }
        
