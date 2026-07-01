from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class CoursesCreate(BaseModel):
    id: int
    code: str = Field(...,min_length = 2, examples=["Python"])
    name: str = Field(...,min_length = 2, examples=["Python Core"])
    duration: int = Field(gt = 0)
    fee: int = Field(gt = 0)

class CourseUpdate(BaseModel):
    code: str = Field(...,min_length = 2, examples=["Python"])
    name: str = Field(...,min_length = 2, examples=["Python Core"])
    duration: int = Field(gt = 0)
    fee: int = Field(gt = 0)

@app.post("/courses", status_code=200)
async def add_courses(new_courses: CoursesCreate):
    for i in courses:
        if i["id"] == new_courses.id:
            raise HTTPException(
                status_code=400, 
                detail="ID đã tồn tại"
            )
        
    courses.append(new_courses.model_dump())
    return {
        "message": "Thêm thành công",
        "data": new_courses
    }

@app.get("/courses")
async def get_show_all(
    keyword: str = Query(None),
    min_fee: int = Query(None, ge=0),
    max_fee: int = Query(None, ge=0)
):
    result = courses

    if keyword:
        keyword = keyword.lower()
        result = [
            course for course in result
            if keyword in course["code"].lower()
            or keyword in course["name"].lower()
        ]

    if min_fee is not None:
        result = [
            course for course in result
            if course["fee"] >= min_fee
        ]

    if max_fee is not None:
        result = [
            course for course in result
            if course["fee"] <= max_fee
        ]

    return {
        "message": "Lấy danh sách thành công",
        "count": len(result),
        "data": result
    }

@app.get("/courses/{course_id}", status_code=200)
async def find_id(course_id: int):
    for i in courses:
        if i["id"] == course_id:
            return {
                "message": "Tìm kiếm thành công",
                "data": i
            }
        
    raise HTTPException(
        status_code=404, 
        detail=f"Không tìm thấy công việc ID {course_id}"
    )

@app.put("/courses/{course_id}", status_code=200)
async def update_courses(course_id: int, update_c: CourseUpdate):
    for i in courses:
        if i["id"] == course_id:
            i.update(update_c.model_dump())
            return {
                "message": "Cập nhật thành công",
                "data": i
            }
        
    raise HTTPException(
        status_code=404, 
        detail=f"Không tìm thấy công việc ID {course_id}"
    )

@app.delete("/courses/{course_id}", status_code=200)
async def delete_id(course_id: int):
    for i in courses:
        if i["id"] == course_id:
            courses.remove(i)
            return {
                "message": "Xóa thành công",
                "data": i
            }
        
    raise HTTPException(
        status_code=404, 
        detail=f"Không tìm thấy công việc ID {course_id}"
    )
