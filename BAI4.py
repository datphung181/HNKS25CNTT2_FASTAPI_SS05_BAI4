from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Input:
# - Path Parameter: product_id.
# - Request Body: code, name, price, stock.

# Output:
# - Thành công: trả về sản phẩm sau khi cập nhật.
# - Thất bại: trả về thông báo lỗi.

# Giải pháp:
# - Tìm sản phẩm theo product_id.
# - Kiểm tra code trùng.
# - Kiểm tra dữ liệu hợp lệ.
# - Cập nhật sản phẩm.
# - Trả về kết quả.

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]


class Product(BaseModel):
    code: str
    name: str
    price: float
    stock: int


@app.put("/products/{product_id}")
def update_product(product_id: int, product: Product):

    # Kiểm tra product_id
    current_product = None

    for item in products:
        if item["id"] == product_id:
            current_product = item
            break

    if current_product is None:
        return {
            "detail": "Product not found"
        }

    # Kiểm tra code trùng
    for item in products:
        if item["id"] != product_id and item["code"] == product.code:
            return {
                "detail": "Product code already exists"
            }

    # Kiểm tra dữ liệu
    if product.name.strip() == "":
        return {
            "detail": "Product name is required"
        }

    if product.price <= 0:
        return {
            "detail": "Price must be greater than 0"
        }

    if product.stock < 0:
        return {
            "detail": "Stock must be greater than or equal to 0"
        }

    # Cập nhật
    current_product["code"] = product.code
    current_product["name"] = product.name
    current_product["price"] = product.price
    current_product["stock"] = product.stock

    return {
        "message": "Cập nhật sản phẩm thành công",
        "data": current_product
    }