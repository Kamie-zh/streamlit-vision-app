import cv2
from PIL import Image #thư viện xử lí ảnh pillow
import numpy as np #thu vien toan hoc
import streamlit as st

def rgb_to_ycrcb():
    st.title("🔁 Chuyển màu RGB sang YCrCb")
    #khai báo đường dẫn file hình
    filehinh = "C:/Users/ADMIN/Downloads/XuLyAnhSo/Streamlit/TestPicture/Lena.jpg"
    #đọc ảnh màu dùng thư viện opencv
    Img = cv2.imread(filehinh, cv2.IMREAD_COLOR)
    #đọc ảnh màu dùng thư viện pil. 
    #để thực hiện các tác vụ xử lí &tính toán thay vì dùng opencv
    ImgPIL = Image.open(filehinh) 
    #tạo ảnh cùng kích thước và mode với ảnh imgPIL

    #ảnh này dùng để chứa kết quả chuyển đổi RGB Sang Grayscale
    Y = Image.new(ImgPIL.mode, ImgPIL.size)
    Cr = Image.new(ImgPIL.mode, ImgPIL.size)
    Cb = Image.new(ImgPIL.mode, ImgPIL.size)
    YCrCbImg = Image.new(ImgPIL.mode, ImgPIL.size)
    #lấy kích thước của ảnh từ imgPIL
    width = ImgPIL.size[0]
    height = ImgPIL.size[1]
    #mỗi ảnh là một ma trận 2 chiều nên sẽ dùng vòng lặp for để
    #đọc hết các điểm ảnh (pixel)có trong ảnh
    for x in range(width):
        for y in range(height):
            #lấy điểm ảnh tại vị trí (x,y)
            R, G, B = ImgPIL.getpixel((x,y))
            
            ky = np.uint8(16 + (65.738*R/256) + (129.057* G/256) + (25.064 * B/256))
            kCr = np.uint8(128 - (37.945 * R/256) - (74.494 * G/256) + (112.439 * B/256))
            kCb = np.uint8(128 + (112.439 * R/256) - (94.154 * G/256) - (18.285 * B/256))

            Y.putpixel((x,y),(ky,ky,ky))
            Cr.putpixel((x,y),(kCr,kCr,kCr))
            Cb.putpixel((x,y),(kCb,kCb,kCb))
            YCrCbImg.putpixel((x,y),(kCb,kCr,ky))
     # Tạo các cột để hiển thị ảnh gọn gàng hơn
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.image(Img[:, :, ::-1], caption="Ảnh RGB Gốc", channels="RGB", use_column_width=True)

    with col2:
        st.image(Y, caption="Kênh Y", channels="RGB", use_column_width=True)

    with col3:
        st.image(Cr, caption="Kênh Cr", channels="RGB", use_column_width=True)

    with col4:
        st.image(Cb, caption="Kênh Cb", channels="RGB", use_column_width=True)

    with col5:
        st.image(YCrCbImg, caption="Tổng hợp YCrCb", channels="RGB", use_column_width=True)