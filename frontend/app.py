import streamlit as st
import requests
import pandas as pd

# Cấu hình API
BACKEND_URL = "http://127.0.0.1:8000"
FIREBASE_API_KEY = "AIzaSyCHsMWaebgg-0Se57HXRKDZWFW2a8ZtPtw" 

st.set_page_config(page_title="Quản Lý Chi Tiêu", layout="centered")

# --- LOGIC XÁC THỰC FIREBASE TẠI FRONTEND ---
def login_firebase(email, password):
    url = f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={FIREBASE_API_KEY}"
    payload = {"email": email, "password": password, "returnSecureToken": True}
    response = requests.post(url, json=payload)
    if response.status_code == 200:
        return response.json()['idToken']
    return None

# Khởi tạo Session State
if 'token' not in st.session_state:
    st.session_state['token'] = None

# --- GIAO DIỆN CHÍNH ---
if st.session_state['token'] is None:
    st.title("Đăng nhập hệ thống")
    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Đăng nhập")
        
        if submit:
            token = login_firebase(email, password)
            if token:
                st.session_state['token'] = token
                st.success("Đăng nhập thành công!")
                st.rerun()
            else:
                st.error("Sai email hoặc mật khẩu.")
else:
    # --- KHI ĐÃ ĐĂNG NHẬP --- 
    headers = {"Authorization": f"Bearer {st.session_state['token']}"}
    
    # Lấy thông tin user từ backend
    user_res = requests.get(f"{BACKEND_URL}/auth/me", headers=headers)
    if user_res.status_code == 200:
        st.sidebar.success(f"Xin chào: {user_res.json().get('email')}")
    else:
        st.session_state['token'] = None
        st.rerun()

    if st.sidebar.button("Đăng xuất"):
        st.session_state['token'] = None
        st.rerun()

    st.title("💰 Quản Lý Chi Tiêu")

    # FORM THÊM CHI TIÊU 
    with st.expander("Thêm khoản chi mới", expanded=True):
        with st.form("expense_form"):
            col1, col2, col3 = st.columns(3)
            with col1:
                amount = st.number_input("Số tiền (VNĐ)", min_value=0.0, step=1000.0)
            with col2:
                category = st.selectbox("Danh mục", ["Ăn uống", "Di chuyển", "Mua sắm", "Lương", "Thưởng", "Khác"])
            with col3:
                transaction_type = st.radio("Loại", ["Chi", "Thu"], horizontal=True)
            note = st.text_input("Ghi chú")
            submitted = st.form_submit_button("Thêm khoản chi")

        if submitted:
            payload = {
                "amount": amount, 
                "category": category, 
                "note": note, 
                "type": transaction_type
            }
            res = requests.post(f"{BACKEND_URL}/expenses", json=payload, headers=headers)
            if res.status_code == 200:
                st.success(f"Đã thêm khoản {transaction_type} thành công!")
                st.rerun()

    # HIỂN THỊ DỮ LIỆU 
    st.subheader("Lịch sử chi tiêu")
    res = requests.get(f"{BACKEND_URL}/expenses", headers=headers)
    
    if res.status_code == 200:
        expenses = res.json()
        if expenses:
            # Hiển thị bằng DataFrame 
            df = pd.DataFrame(expenses)
            df['timestamp'] = pd.to_datetime(df['timestamp']).dt.strftime('%Y-%m-%d %H:%M')
            df = df[['timestamp', 'type', 'category', 'amount', 'note']] 
            df.columns = ['Thời gian', 'Loại', 'Danh mục', 'Số tiền', 'Ghi chú']
            st.dataframe(df, width="stretch")
            
            # Biểu đồ
            st.subheader("Phân tích giao dịch")
            col_chart1, col_chart2 = st.columns(2)

            with col_chart1:
                 st.write("Tổng Chi theo danh mục")
                 df_chi = df[df['Loại'] == 'Chi']
                 if not df_chi.empty:
                    st.bar_chart(df_chi.groupby("Danh mục")["Số tiền"].sum())

            with col_chart2:
                st.write("Tổng Thu theo danh mục")
                df_thu = df[df['Loại'] == 'Thu']
                if not df_thu.empty:
                    st.bar_chart(df_thu.groupby("Danh mục")["Số tiền"].sum(), color="#28a745")

