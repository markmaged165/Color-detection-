import cv2
from PIL import Image
from util_fun import get_limits

color_yellow = [0, 255,255]  # yellow in BGR x

path = r"C:\Users\markm_pxjw4kd\OneDrive\Desktop\luminas\color _detection\video_2025-01-23_16-05-38.mp4"

video = cv2.VideoCapture(path)


fbs = int(video.get(cv2.CAP_PROP_FPS))
print(fbs)
st = 1
while 1:

    st, frame = video.read()
    print(st)

    if st == 0:
        print(f"st = {st}")
        break

    hsv_vid = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    lowerLimit, upperLimit = get_limits(color_yellow)
    print(lowerLimit,upperLimit)

    # mask is a variable that stored the image of yellow object only in the frame and it is a(nympy array) we can imshow it
    mask = cv2.inRange(hsv_vid,lowerLimit,upperLimit)
    print("mask is",mask)

    #mask_ is avariable that stored the place of the yellow object in the frame and it is class

    mask_ = Image.fromarray(mask)

    print("mask ---",mask_)

    # # #we can't use the position from mask_ so we use .getbox()
    # # bondary_box = mask_.getbbox()


    # # # return table of 4 numbers that represent rectangle boundary and it is tuple and return NONE if there is an object
    # # print("boundary box",bondary_box)

    # if bondary_box:
    #     x1, y1, w, h = bondary_box
         
    #     box_1 = cv2.rectangle(frame, (x1, y1), (w, h),(0, 0, 255), 4)
    contours,hy=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    
    # nums of contours 
    print("Number of Contours found = " + str(len(contours)))

    
    for contour in contours:
        x, y, w, h = cv2.boundingRect(contour)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)
    
    if st:
         cv2.imshow("video",frame)
        #  cv2.imshow("video",hsv_vid)
        #  cv2.imshow("video",mask)

    print(ord("x"))

    if cv2.waitKey(fbs) & 0xff == ord("q") :
        break

video.release()
cv2.destroyAllWindows()
