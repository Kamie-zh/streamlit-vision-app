import streamlit as st
import numpy as np
import cv2 as cv
import joblib
import tempfile

st.subheader('Nhận dạng khuôn mặt trong video/webcam')

# Tạo khung hiển thị video
FRAME_WINDOW = st.image([])

# Cấu hình trạng thái "stop"
if 'stop' not in st.session_state:
    st.session_state.stop = False

# Thêm nút stop
press = st.button('Stop')
if press:
    st.session_state.stop = not st.session_state.stop  # Đảo ngược trạng thái stop

# Tùy chọn chọn nguồn video (webcam hoặc tải video)
video_source = st.radio("Chọn nguồn video:", ["Webcam", "Tải video"])

# Khởi tạo cap (webcam hoặc video)
cap = None  # Khởi tạo cap là None trước

if video_source == "Webcam":
    cap = cv.VideoCapture(0)  # Sử dụng webcam

elif video_source == "Tải video":
    # Tải video từ người dùng
    uploaded_video = st.file_uploader("Tải video lên", type=["mp4", "mov", "avi", "mkv"])
    if uploaded_video is not None:
        # Tạo thư mục tạm trên hệ thống Windows
        temp_dir = tempfile.gettempdir()  # Thư mục tạm của hệ thống
        video_path = temp_dir + "/uploaded_video.mp4"
        
        # Lưu video tải lên vào tệp tạm
        video_bytes = uploaded_video.read()
        with open(video_path, 'wb') as f:
            f.write(video_bytes)
        
        cap = cv.VideoCapture(video_path)  # Đọc video từ tệp tải lên

if cap is None:
    st.error("Chưa có video hoặc webcam. Vui lòng chọn nguồn video.")
else:
    # Thực hiện nhận diện khuôn mặt
    svc = joblib.load('svc.pkl')
    mydict = ['HaiLong', 'HoangPhuc', 'KimMan', 'NgocNhien', 'NhatTruong']

    # Màu sắc cho từng người
    person_colors = {
        'HaiLong': (0, 255, 0),  # Xanh lá
        'HoangPhuc': (255, 0, 0),  # Đỏ
        'KimMan': (0, 0, 255),  # Xanh dương
        'NgocNhien': (255, 255, 0),  # Vàng
        'NhatTruong': (0, 255, 255),  # Cyan
    }

    # Hàm vẽ khung và tên cho từng khuôn mặt
    def visualize(input, faces, fps, thickness=2):
        if faces[1] is not None:
            for idx, face in enumerate(faces[1]):
                coords = face[:-1].astype(np.int32)
                # Lấy tên và màu cho từng người
                name = mydict[svc.predict(recognizer.feature(recognizer.alignCrop(input, face)))[0]]
                color = person_colors.get(name, (255, 255, 255))  # Màu trắng mặc định

                # Vẽ khung cho khuôn mặt
                cv.rectangle(input, (coords[0], coords[1]), (coords[0]+coords[2], coords[1]+coords[3]), color, thickness)
                # Hiển thị tên người
                cv.putText(input, name, (coords[0], coords[1] - 10), cv.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

        cv.putText(input, 'FPS: {:.2f}'.format(fps), (1, 16), cv.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    if __name__ == '__main__':
        # Thiết lập các bộ nhận diện khuôn mặt
        detector = cv.FaceDetectorYN.create('face_detection_yunet_2023mar.onnx', "", (320, 320), 0.9, 0.3, 5000)
        recognizer = cv.FaceRecognizerSF.create('face_recognition_sface_2021dec.onnx', "")

        tm = cv.TickMeter()

        frameWidth = int(cap.get(cv.CAP_PROP_FRAME_WIDTH))
        frameHeight = int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))
        detector.setInputSize([frameWidth, frameHeight])

        while True:
            # Kiểm tra trạng thái "stop"
            if st.session_state.stop:
                frame_stop = cv.imread('stop.jpg')
                FRAME_WINDOW.image(frame_stop, channels='BGR')  # Hiển thị ảnh stop
                break  # Dừng vòng lặp và webcam/video

            hasFrame, frame = cap.read()
            if not hasFrame:
                break

            # Nhận diện khuôn mặt
            tm.start()
            faces = detector.detect(frame)  # faces là tuple (kết quả nhận diện)
            tm.stop()

            # Nếu phát hiện khuôn mặt
            if faces[1] is not None:
                face_align = recognizer.alignCrop(frame, faces[1][0])
                face_feature = recognizer.feature(face_align)
                test_predict = svc.predict(face_feature)
                result = mydict[test_predict[0]]

            # Vẽ kết quả lên ảnh
            visualize(frame, faces, tm.getFPS())

            # Hiển thị kết quả trong Streamlit
            FRAME_WINDOW.image(frame, channels='BGR')

        cap.release()
        cv.destroyAllWindows()
