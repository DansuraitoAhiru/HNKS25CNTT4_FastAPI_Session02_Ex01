# code gốc
# from fastapi import FastAPI
# app = FastAPI()
# students = ["An", "Binh", "Cuong"]
# @app.get("/getstudents")
# def get_student():
#     return "Danh sach sinh vien " + str(students)

# phân tích lỗi:
# Luồng khi gọi /getStudents
# Client gửi request GET /getstudents -> Uvicorn nhận request -> FastAPI kiểm tra Route -> Tìm thấy endpoint /getstudents thì gọi hàm get_student()
# -> Hàm trả về chuỗi -> FastAPI đóng gói chuỗi thành JSON Response -> Trả kết quả về client
# FastAPI không nên trả về string trong API JSON vì sai với tiêu chuẩn REST API, thường có dạng key-value, bên client khó xử lý dữ liệu, khó mở rộng
# lỗi trong thiết kế REST endpoint (naming convention) là đặt tên bằng động từ, trong khi trong Rest quy tắc đặt tên thường là danh từ số nhiều

# Sửa
from fastapi import FastAPI
app = FastAPI()
students = ["An", "Binh", "Cuong"]
@app.get("/students")
def get_student():
    return {
        "message": "Danh sách sinh viên đang học",
        "data": students
    }