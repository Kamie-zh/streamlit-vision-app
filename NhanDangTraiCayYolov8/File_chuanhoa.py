import os
import numpy as np
import cv2
path = 'TraiCayScratch/TraiCayScratch/Xoai/'
path_dest = 'TraiCay640x640/TraiCay640x640/Xoai/'
lst_dir = os.listdir(path)
dem = 0
for filename in lst_dir:
    print(filename)
    fullname = os.path.join(path, filename) # Dùng os.path.join để nối đúng đường dẫn
    imgin = cv2.imread(fullname, cv2.IMREAD_COLOR)

    if imgin is None:  # Kiểm tra nếu file không thể đọc
        print(f"Không thể mở file: {fullname}")
        continue

    M, N, C = imgin.shape
    if M > N:
        imgout = np.zeros((M,M,3), np.uint8) + 255
        imgout[:M,:N,:] = imgin
    elif M < N:
        imgout = np.zeros((N,N,3), np.uint8) + 255
        imgout[:M,:N,:] = imgin
    else:
        imgout = imgin.copy()
    imgout = cv2.resize(imgout, (640, 640))
    fullname_dest = os.path.join(path_dest, f'Xoai{dem:03d}.jpg')  # Dùng os.path.join và f-string
    cv2.imwrite(fullname_dest, imgout)
    dem = dem + 1