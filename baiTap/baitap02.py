# from fastapi import FastAPI
# app = FastAPI()
# orders = [
#     {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
#     {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
#     {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
#     {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
# ]
# @app.get("/orders/status/{status}")
# def get_orders_by_status(status: str):
#     return orders


# (1) Phân tích lỗi:
# câu 1: Endpoint hiện tại có path parameter

# câu 2: path parameter trong bài này là {status}

# câu 3: khi gọi /orders/status/pending biến status nhận giá trị là chuỗi "pending"

# câu 4: API hiện tại trả về sai dữ liệu là vì chưa lọc các orders mà mình cần xem mà lại hiển thị lại biến orders chung của tất cả order nên nó hiển thị tất cả và sai yêu cầu

# câu 5: dòng return orders khiến API bỏ qua giá trị status


from fastapi import FastAPI, HTTPException, status
app = FastAPI()
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]
@app.get("/orders/status/{status}", status_code=status.HTTP_200_OK)
def get_orders_by_status(status: str):
    
    # mình phải kiểm tra status nó đúng dạng không
    val_status = ["pending", "paid", "cancelled"]

    if status not in val_status:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Trạng thái đơn hàng không tồn tại!"
        )
    
    fillered_orders = [order for order in orders if order.get("status") == status]

    return fillered_orders