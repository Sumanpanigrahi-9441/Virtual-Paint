
import cv2
import mediapipe as mp
import numpy as np

mpHands = mp.solutions.hands
hands = mpHands.Hands(
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mpDraw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

canvas = None

drawColor = (255, 0, 255)

xp, yp = 0, 0

while True:
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)

    if canvas is None:
        canvas = np.zeros_like(img)

    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    cv2.rectangle(img, (0,0), (100,65), (255,0,255), -1)
    cv2.putText(img, "Pink", (15,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (255,255,255), 2)

    cv2.rectangle(img, (120,0), (220,65), (255,0,0), -1)
    cv2.putText(img, "Blue", (135,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (255,255,255), 2)

    cv2.rectangle(img, (240,0), (340,65), (0,255,0), -1)
    cv2.putText(img, "Green", (245,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (255,255,255), 2)

    cv2.rectangle(img, (360,0), (480,65), (0,0,0), -1)
    cv2.putText(img, "Eraser", (370,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (255,255,255), 2)

    if results.multi_hand_landmarks:

        for handLms in results.multi_hand_landmarks:

            h, w, c = img.shape

            x1 = int(handLms.landmark[8].x * w)
            y1 = int(handLms.landmark[8].y * h)

            x2 = int(handLms.landmark[12].x * w)
            y2 = int(handLms.landmark[12].y * h)

            mpDraw.draw_landmarks(
                img,
                handLms,
                mpHands.HAND_CONNECTIONS
            )

            if abs(y2 - y1) < 40:

                xp, yp = 0, 0

                if y1 < 65:

                    if 0 < x1 < 100:
                        drawColor = (255,0,255)

                    elif 120 < x1 < 220:
                        drawColor = (255,0,0)

                    elif 240 < x1 < 340:
                        drawColor = (0,255,0)

                    elif 360 < x1 < 480:
                        drawColor = (0,0,0)

            else:

                cv2.circle(img, (x1,y1), 10,
                           drawColor, cv2.FILLED)

                if xp == 0 and yp == 0:
                    xp, yp = x1, y1

                thickness = 25 if drawColor == (0,0,0) else 8

                cv2.line(canvas,
                         (xp,yp),
                         (x1,y1),
                         drawColor,
                         thickness)

                xp, yp = x1, y1

    gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    _, inv = cv2.threshold(gray, 50, 255,
                           cv2.THRESH_BINARY_INV)

    inv = cv2.cvtColor(inv, cv2.COLOR_GRAY2BGR)

    img = cv2.bitwise_and(img, inv)
    img = cv2.bitwise_or(img, canvas)

    cv2.imshow("Virtual Paint", img)

    key = cv2.waitKey(1)

    if key == ord('c'):
        canvas = np.zeros_like(img)

    elif key == ord('s'):
        cv2.imwrite("drawing.png", canvas)
        print("Saved!")

    elif key == 27:
        break

cap.release()
cv2.destroyAllWindows()