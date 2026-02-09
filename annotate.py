import cv2
import matplotlib.pyplot as plt

#step 1 - load image

image = cv2.imread("example (1) (1).jpg")

# convert bgr2rgb for correct colour display with matplotlib

imagergb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
height, width, _ = imagergb.shape

#step 2 - plot 2 rectangles

    #rectangle 1 - top left corner:

rectanglew, rectangleh = 150, 150
topleft1 = (20, 20)
bottomright1 = (topleft1[0]+rectanglew, topleft1[1]+rectangleh)
cv2.rectangle(imagergb, topleft1, bottomright1, (0, 255, 255), 3)

rectanglew1, rectangleh1 = 300, 250
topleft2 = (1800, 1100)
bottomright1 = (topleft1[0]+rectanglew1, topleft2[1]+rectangleh1)
cv2.rectangle(imagergb, topleft2, bottomright1, (251, 104, 55), -1)

#step 3 - make circle

c1x = 1160
c1y = 550
cv2.circle(imagergb, (c1x, c1y), 100, (255,61,52), 30)

c2x = 690
c2y = 415
cv2.circle(imagergb, (c2x, c2y), 275, (25,161,252), 10)

cv2.line(imagergb, (c1x, c1y), (c2x, c2y), (255, 255, 255), 10)
cv2.putText(imagergb, "A family are enjoying their day", (400, 1270), cv2.FONT_HERSHEY_SIMPLEX, 2.7, (0,0,0), 2, cv2.LINE_AA)

cv2.arrowedLine(imagergb, (1000, 1225), (1000, 800), (0, 0, 0), 10, tipLength = 0.5)

#step 4 - display image

plt.figure(figsize = (12,8))
plt.imshow(imagergb)
plt.title("annotated image")
plt.show()
