from fastapi import FastAPI, HTTPException, status

# kiểm soát và xử lý dữ liệu đầu vào của người dùng
from pydantic import BaseModel, Field

app = FastAPI(
    title="Manager Students",
    description="Đây là API quản lý sinh viên rikkei",
    version="1.0.0"
)

class StudentSchema(BaseModel):
    username: str
    password: str
    age: int
    status: bool = True


# tạo Mock data (dữ liệu mẫu):
student_dtb = [
    {"id": 1, "username": "Tấn Duy", "password": "tanDuy12345", "age": 18, "status": True},
    {"id": 2, "username": "Nguyễn Nam", "password": "nam1111", "age": 26, "status": True},
    {"id": 3, "username": "Nam Đào", "password": "namdao2222", "age": 17, "status": False},
    {"id": 4, "username": "Van B", "password": "vanB54321#", "age": 35, "status": True}
]

# tạo api để lấy danh sách sinh viên
@app.get("/students/all", tags=["Student"])
def get_all_students():
    return {
        "status_code": 200,
        "message": "Lấy danh sách thành công!",
        "data": student_dtb
    }

# tạo api để thêm sinh viên
@app.post("/students", tags=["Student"], status_code=status.HTTP_201_CREATED)
def add_student(student: StudentSchema):
    student_id = len(student_dtb) + 1
    new_student = {
        "id": student_id,
        "username": student.username,
        "password": student.password,
        "age": student.age,       
        "status": student.status  
    }
    student_dtb.append(new_student)
    return {
        "status_code": 201,
        "message": "Thêm sinh viên thành công",
        "data": new_student
    }



# lấy danh sách sinh viên nhưng lọc theo điều kiện 
# query parameter
@app.get("/students/conditions", tags=["Student"])
def get_students(keyword: str, limit: int = 10, status: bool = True):
    filtered = []
    for value in student_dtb:
        # Kiểm tra keyword và status
        if keyword.lower() in value.get("username", "").lower() and value.get("status") == status:
            filtered.append(value)
    
    if not filtered:
        return {"message": "Không tìm thấy sinh viên nào phù hợp!"}
        
    return {"status_code": 200, "data": filtered[:limit]}


# tạo api để lấy 1 sinh viên cụ thể (path parameter)
@app.get("/students/{student_id}",tags=["Student"])
def get_student(student_id: int):
    for student in student_dtb:
        if student_id == student.get("id"):
            return {
                "status_code": 200,
                "message": "Lấy sinh viên thành công!",
                "data": student
            }
    return {
        "status_code": 400,
        "message": "Không tìm thấy!"
    }

# Xóa sinh viên theo ID
@app.delete("/student/{student_id}", tags=["Student"], status_code=status.HTTP_200_OK)
def remove_student(student_id: int):
    student_find = next((std for std in student_dtb if std.get("id") == student_id), None)
    if student_find is None:
            raise HTTPException(
                status_code = 404,
                detail = "Không tìm thấy"
            )
    student_dtb.remove(student_find)
    return {
        "status_code": 203,
        "message": "Xóa sinh viên thành công!",
        "data": student_find
    }
    

# chỉnh sửa thông tin theo id
@app.patch("/student/{student_id}", tags=["Student"])
def update_student(student_id: int, student: StudentSchema):
    student_find = next((std for std in student_dtb if std.get("id") == student_id), None)
    if student_find is None:
            raise HTTPException(
                status_code = 404,
                detail = "Không tìm thấy"
            )
    student_find["username"] = student.username
    student_find["password"] = student.password
    student_find["age"] = student.age
    student_find["status"] = student.status
    return {
        "status_code": 201,
        "message": "Update sinh viên thành công",
        "data": student_find
    }