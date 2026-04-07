import streamlit as st

# Cấu hình giao diện
st.set_page_config(page_title="Ứng dụng Nhận Diện", layout="wide")

# CSS tùy chỉnh cho màu nền và giao diện
st.markdown("""
    <style>
        body {
            background-color: #1c1c1c; /* Màu nền đen cho toàn bộ trang web */
            color: #ff69b4; /* Màu chữ hồng */
        }
        .main {
            background-color: #1c1c1c; /* Nền đen cho phần chính của trang */
        }
        .stApp {
            background-color: #1c1c1c; /* Nền đen cho toàn bộ ứng dụng */
        }
        h1, h2, h3, h4 {
            color: #f8bbd0; /* Chữ hồng cho các tiêu đề */
        }
        .st-emotion-cache-1gv3huu {
            background-color: #1c1c1c !important; 
        }
        .st-emotion-cache-1whx7iy p {
            word-break: break-word;
            margin-bottom: 0px;
            font-size: 18px;
            color: #ec407a !important;  /* Đổi màu chữ thành hồng đậm với !important */
        }
        /* Giữ màu hồng cho tất cả phần sidebar */
        .st-emotion-cache-1gv3huu * {
            color: #ff69b4 !important;  /* Màu hồng cho sidebar */
        }
        .st-al {
            color: #A5D6A7;  /* Đổi màu chữ thành màu xanh lá nhạt */
        }
        .st-emotion-cache-1b0udgb {
            font-family: "Source Sans Pro", sans-serif;
            font-size: 16px;
            color: #bbdefb;
            text-align: center;
            margin-top: 0.375rem;
            overflow-wrap: break-word;
            padding: 0.125rem;
        }
    </style>
""", unsafe_allow_html=True)

# Trang chính hiển thị ảnh + tiêu đề
st.markdown("<h1 style='text-align: center;'>🖥️ Project Xử Lý Ảnh Số 🖥️</h1>", unsafe_allow_html=True)
st.markdown("---")

st.markdown("## 👩‍💻 Thành viên nhóm")

col1, col2 = st.columns(2)

with col1:
    st.image("kimman.jpg", caption="👩‍🎓 Trương Thị Kim Mẫn - 22110182", use_column_width=True)

with col2:
    st.image("nhattruong.jpg", caption="🧑‍🎓 Lư Nhật Trường - 22110257", use_column_width=True)

st.markdown("---")

# Sidebar chia nhóm chức năng
app_category = st.sidebar.radio("📂 Chọn danh mục:", ["Trang chủ", "Ứng dụng nhận dạng", "Xử lý ảnh"])

if app_category == "Trang chủ":
    st.success("🔍 Chọn một chức năng ở sidebar để bắt đầu sử dụng ứng dụng!")

elif app_category == "Ứng dụng nhận dạng":
    task = st.sidebar.radio("Chọn chức năng:", ["Nhận diện khuôn mặt", "Phát hiện trái cây", "Nhận dạng màu sắc"])

    if task == "Nhận diện khuôn mặt":
        with open("KhuonMatStreamlit.py", "r", encoding="utf-8") as f:
            exec(f.read(), globals())

    elif task == "Phát hiện trái cây":
        with open("TraiCayStreamlit.py", "r", encoding="utf-8") as f:
            exec(f.read(), globals())

    elif task == "Nhận dạng màu sắc":
        import Mausac
        Mausac.detect_yellow()

elif app_category == "Xử lý ảnh":
    task = st.sidebar.radio("Chọn chức năng:", ["Làm nét ảnh", "RGB → YCrCb"])

    if task == "Làm nét ảnh":
        import LamNetAnh
        LamNetAnh.lamnet()

    elif task == "RGB → YCrCb":
        import rgbChuyenycrcb
        rgbChuyenycrcb.rgb_to_ycrcb()