colors = {

    "pink": (255, 0, 255),

    "blue": (255, 0, 0),

    "green": (0, 255, 0),

    "eraser": (0, 0, 0)

}


def get_thickness(color):

    if color == (0, 0, 0):
        return 25

    return 8