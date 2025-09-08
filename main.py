import cv2

import imutils

cam = cv2.VideoCapture(0)
cascade_src = 'cars.xml' # load the XML alg
car_cascade = cv2.CascadeClassifier(cascade_src)
while True:
    ret, img = cam.read()
    img = imutils.resize(img, width=600) # Resize the frame
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cars = car_cascade.detectMultiScale(gray, 1.1, 1)
    for (x, y, w, h) in cars:
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 10)
    cv2.imshow('Frame', img)

    b = str(len(cars))
    a = int(b)
    n = a
    print("------------------------------------------------------------")
    print("North: %d " %(n))
    if n>=8:
        print("North more   traffic , Please on the RED Siginal")
    else:
        print("No traffic")
        
    if cv2.waitKey(33) == 27:
        break
cam.release()
cv2.destroyAllWindows()




 