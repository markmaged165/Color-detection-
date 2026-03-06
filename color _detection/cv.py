import cv2
from PIL import Image
from util_fun import get_limits

path = r"C:\Users\markm_pxjw4kd\OneDrive\Desktop\luminas\color _detection\video_2025-01-23_16-05-38.mp4"
video = cv2.VideoCapture(path)
fbs = int(video.get(cv2.CAP_PROP_FPS))
print(fbs)

while 1:

    st, frame = video.read()
    print(st)

    if st == 0:
        print(f"st = {st}")
        break
    if st:
         cv2.imshow("video",frame)
        #  cv2.imshow("video",hsv_vid)
        #  cv2.imshow("video",mask)

    if cv2.waitKey(fbs) & 0xff == ord("q") :
        break

video.release()
cv2.destroyAllWindows()

