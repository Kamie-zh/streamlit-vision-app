import os
import json

# Chỉ xử lý 2 lớp: cam và xoai
label_map = {'Cam': 3, 'Xoai': 4}  # Cập nhật số label theo file data.yaml

# Đường dẫn chứa các file JSON
json_dir = 'C:/Users/ADMIN/Downloads/NhanDangTraiCayYolov8/TraiCay640x640/TraiCay640x640/json'  # ← Thay bằng thư mục chứa các file .json của cam và xoai
output_dir = os.path.join(json_dir, 'labels')  # Lưu file .txt ở thư mục 'labels'

os.makedirs(output_dir, exist_ok=True)

# Lặp qua tất cả các file JSON trong thư mục
for file in os.listdir(json_dir):
    if file.endswith('.json'):
        json_path = os.path.join(json_dir, file)
        with open(json_path, 'r') as f:
            data = json.load(f)

        image_width = data['imageWidth']
        image_height = data['imageHeight']

        txt_filename = os.path.splitext(file)[0] + '.txt'
        txt_path = os.path.join(output_dir, txt_filename)

        with open(txt_path, 'w') as out_file:
            for shape in data['shapes']:
                label = shape['label']
                if label not in label_map:
                    continue  # Bỏ qua nếu không phải cam hoặc xoai

                points = shape['points']
                x_coords = [p[0] for p in points]
                y_coords = [p[1] for p in points]
                x_min, x_max = min(x_coords), max(x_coords)
                y_min, y_max = min(y_coords), max(y_coords)

                # Chuyển sang YOLO format: class x_center y_center width height (normalized)
                x_center = (x_min + x_max) / 2.0 / image_width
                y_center = (y_min + y_max) / 2.0 / image_height
                width = (x_max - x_min) / image_width
                height = (y_max - y_min) / image_height

                out_file.write(f"{label_map[label]} {x_center:.6f} {y_center:.6f} {width:.6f} {height:.6f}\n")

print("✅ Chuyển đổi hoàn tất! File .txt đã lưu trong thư mục:", output_dir)
