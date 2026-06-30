# from fastapi import FastAPI
# app = FastAPI()
# products = [
#     {"id": 1, "name": "Laptop Dell", "price": 15000000},
#     {"id": 2, "name": "Chuột Logitech", "price": 350000},
#     {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
# ]
# @app.get("/products/product_id")
# def get_product_detail(product_id: int):
#     for product in products:
#         if product["id"] == product_id:
#             return product

#     return {
#         "message": "Không tìm thấy sản phẩm"
#     }

# (1): Phân tích lỗi
# câu 1: khi gọi GET/products/1 API trả về 404 Not Found là vì code trên chỉ có endpoint là GET/products/product_id

# câu 2: dòng {def get_product_detail(product_id: int):} đang khai báo sai Path Parameter

# câu 3: /products/product_id không có cặp ngoặc nhọn {} nên API nó cho rằng là vẫn là một endpoint dạng chuỗi tĩnh chứ không hiểu là một biến động để người dùng nhập vào

# câu 4: endpoint đúng là "/products/{product_id}"

from fastapi import FastAPI, HTTPException, status
app = FastAPI()
products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]
@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Không tìm thấy sản phẩm mang id này!"
    )