import cv2
import numpy as np

class Canvas:

    def __init__(self):
        self.canvas = None

    def create(self, img):

        if self.canvas is None:
            self.canvas = np.zeros_like(img)

        return self.canvas

    def draw(self,
             xp,
             yp,
             x1,
             y1,
             color,
             thickness):

        cv2.line(
            self.canvas,
            (xp, yp),
            (x1, y1),
            color,
            thickness
        )

    def clear(self):

        self.canvas[:] = 0

    def save(self):

        cv2.imwrite(
            "output/drawings/drawing.png",
            self.canvas
        )