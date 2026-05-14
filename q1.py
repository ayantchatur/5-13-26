import cv2
import numpy as np
import time
print(cv2.__version__)
raw_video=cv2.VideoCapture("video.mp4")
# time.sleep(1)
# count = 0
# background = 0
# for i in range(60):
#     return_val, background = raw_video.read()
#     if return_val == False:
#         continue
# print(background)
# background = np.flip(background, axis = 1)
# count += 1
while raw_video.isOpened():
    ret,frame = raw_video.read()
    if not ret:
        break
    flipFrame=np.flip(frame,axis=0)
    cv2.imshow("Flipped Frame", flipFrame)
    key=cv2.waitKey(10)
    if key == 27:
        break
raw_video.release()
cv2.destroyAllWindows()