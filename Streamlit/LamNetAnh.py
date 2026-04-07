import streamlit as st
import cv2
from PIL import Image
import numpy as np

def lamnet():
    st.title("🖼️ Làm nét ảnh")

    filehinh = "C:/Users/ADMIN/Downloads/XuLyAnhSo/Streamlit/TestPicture/Lena.jpg"
    img = cv2.imread(filehinh, cv2.IMREAD_COLOR)
    imgPIL = Image.open(filehinh)
    Hinhlamnet = Image.new(imgPIL.mode, imgPIL.size)

    w, h = Hinhlamnet.size
    matrix = np.array([[0, -1, 0], [-1, 4 , -1], [0, -1, 0]])

    for x in range(1, w - 1):
        for y in range(1, h - 1):
            Rs = Gs = Bs = 0

            for i in range(x - 1, x + 2):
                for j in range(y - 1, y + 2):
                    R, G, B = imgPIL.getpixel((i, j))
                    Rs += R * matrix[i - x + 1, j - y + 1]
                    Gs += G * matrix[i - x + 1, j - y + 1]
                    Bs += B * matrix[i - x + 1, j - y + 1]

            Rs1, Gs1, Bs1 = imgPIL.getpixel((x, y))
            DKR = Rs1 + Rs
            DKG = Gs1 + Gs
            DKB = Bs1 + Bs

            # Clamp giá trị pixel về [0, 255]
            DKR = min(max(DKR, 0), 255)
            DKG = min(max(DKG, 0), 255)
            DKB = min(max(DKB, 0), 255)

            Hinhlamnet.putpixel((x, y), (int(DKR), int(DKG), int(DKB)))

        # Hiển thị ảnh gốc và ảnh đã làm nét song song
        # Hiển thị ảnh gốc và ảnh đã làm nét
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    ketqua_np = np.array(Hinhlamnet)
    col1, col2 = st.columns(2)

    with col1:
        st.image(img_rgb, caption="Ảnh gốc", use_column_width=True)

    with col2:
        st.image(ketqua_np, caption="Ảnh làm nét", use_column_width=True)

