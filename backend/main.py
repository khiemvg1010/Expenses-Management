from fastapi import FastAPI, Depends, HTTPException, Header
from pydantic import BaseModel
import firebase_admin
from firebase_admin import credentials, firestore, auth
from typing import List, Optional
from datetime import datetime
from fastapi.middleware.cors import CORSMiddleware

# Khởi tạo Firebase Admin SDK
cred = credentials.Certificate("firebase-key.json") 
firebase_admin.initialize_app(cred)
db = firestore.client()

app = FastAPI(title="Expense API")

# Cấu hình CORS để Frontend (Streamlit) có thể gọi được API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ExpenseCreate(BaseModel):
    amount: float
    category: str
    type: str
    note: Optional[str] = ""

class ExpenseResponse(ExpenseCreate):
    id: str
    timestamp: str

# --- Xác thực Token từ Frontend --- 
def verify_token(authorization: str = Header(...)):
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid token format")
    token = authorization.split("Bearer ")[1]
    try:
        decoded_token = auth.verify_id_token(token)
        return decoded_token['uid'] # Trả về User ID
    except Exception as e:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

# --- ENDPOINTS BẮT BUỘC ---
@app.get("/") 
def read_root():
    return {"message": "Welcome to Expense API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/auth/me") 
def get_current_user(uid: str = Depends(verify_token)):
    user = auth.get_user(uid)
    return {"uid": uid, "email": user.email}

# --- ENDPOINTS FEATURE CHÍNH --- 
@app.post("/expenses", response_model=ExpenseResponse) 
def add_expense(expense: ExpenseCreate, uid: str = Depends(verify_token)):
    """Lưu một khoản chi mới vào Firestore"""
    doc_ref = db.collection('users').document(uid).collection('expenses').document()
    
    data = expense.model_dump()
    data['timestamp'] = datetime.now().isoformat()
    
    doc_ref.set(data)
    
    return ExpenseResponse(id=doc_ref.id, **data)

@app.get("/expenses", response_model=List[ExpenseResponse]) 
def get_expenses(uid: str = Depends(verify_token)):
    """Lấy danh sách các khoản chi của user"""
    expenses_ref = db.collection('users').document(uid).collection('expenses')
    docs = expenses_ref.order_by('timestamp', direction=firestore.Query.DESCENDING).stream()
    
    result = []
    for doc in docs:
        data = doc.to_dict()
        result.append(ExpenseResponse(id=doc.id, **data))
    return result

