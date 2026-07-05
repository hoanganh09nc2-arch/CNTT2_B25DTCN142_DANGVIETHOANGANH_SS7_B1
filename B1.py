from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {
        "id": 1,
        "customer_name": "Nguyen Van A",
        "total_amount": 1500000.0,
        "profit_margin": 0.25,       
        "supplier_id": "SUP_DELL_01" 
    },
    {
        "id": 2,
        "customer_name": "Tran Thi B",
        "total_amount": 350000.0,
        "profit_margin": 0.30,        
        "supplier_id": "SUP_LOGI_02"  
    }
]

class OrderPublicResponse(BaseModel):
    id: int
    customer_name: str
    total_amount: float

@app.get("/orders/{order_id}", response_model=OrderPublicResponse)
def get_order_detail(order_id: int):
    for order in orders_db:
        if order["id"] == order_id:
            return order
    raise HTTPException(status_code=404, detail="Order not found")









# STT 1  
# Dữ liệu gửi lên: order_id = 999  
# Kết quả hiện tại: HTTP 200 OK + Body {"message": "Order not found"}  
# Kết quả đúng mong muốn: HTTP 404 Not Found + Body {"detail": "Order not found"}  
# Lỗi phát hiện: API trả về mã trạng thái sai (200 thay vì 404).

# STT 2  
# Dữ liệu gửi lên: order_id = 1  
# Kết quả hiện tại: HTTP 200 OK + Body {"id":1,"customer_name":"Nguyen Van A","total_amount":1500000.0,"profit_margin":0.25,"supplier_id":"SUP_DELL_01"}  
# Kết quả đúng mong muốn: HTTP 200 OK + Body {"id":1,"customer_name":"Nguyen Van A","total_amount":1500000.0}  
# Lỗi phát hiện: API lộ thông tin nhạy cảm (profit_margin, supplier_id).

