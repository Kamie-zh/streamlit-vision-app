import streamlit as st
import cv2
import numpy as np
from PIL import Image
from ultralytics import YOLO
from ultralytics.utils.plotting import Annotator

# Load model
model = YOLO("best.onnx", task="detect")


#st.set_page_config(page_title="Xử lý ảnh số", layout="centered")
st.title("🖼️ XỬ LÝ ẢNH SỐ - PHÁT HIỆN TRÁI CÂY")

# Sidebar
with st.sidebar:
    st.header("🎯 Tùy chọn")
    image_type = st.radio("Chế độ ảnh:", ["Màu"])
    conf_threshold = st.slider("Ngưỡng độ tin cậy", 0.1, 1.0, 0.5, step=0.05)
    st.markdown("---")
    st.write("📂 Tải ảnh lên để xử lý")

# Ảnh đầu vào
uploaded_file = st.file_uploader("📁 Chọn ảnh", type=["jpg", "png", "jpeg", "bmp", "tif", "webp"])

if uploaded_file is not None:
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)


    imgin = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
    img_show = cv2.cvtColor(imgin, cv2.COLOR_BGR2RGB)

    st.image(img_show, caption="📸 Ảnh gốc", use_column_width=True)

    # Nút dự đoán
    if st.button("🚀 Dự đoán"):
        imgout = cv2.cvtColor(imgin, cv2.COLOR_GRAY2BGR) if len(imgin.shape) == 2 else imgin.copy()
        names = model.names
        results = model.predict(imgin, conf=conf_threshold, verbose=False)
        annotator = Annotator(imgout)

        boxes = results[0].boxes.xyxy.cpu()
        clss = results[0].boxes.cls.cpu().tolist()
        confs = results[0].boxes.conf.tolist()

        for box, cls, conf in zip(boxes, clss, confs):
            label = f"{names[int(cls)]} {conf:.2f}"
            annotator.box_label(box, label=label, txt_color=(255, 0, 0), color=(255, 255, 255))

        # Hiển thị ảnh kết quả
        img_result = cv2.cvtColor(imgout, cv2.COLOR_BGR2RGB)
        st.image(img_result, caption="✅ Ảnh kết quả", use_column_width=True)

        # Nút tải ảnh
        st.download_button(
            "💾 Tải ảnh kết quả",
            data=cv2.imencode(".jpg", img_result)[1].tobytes(),
            file_name="ket_qua.jpg",
            mime="image/jpeg"
        )