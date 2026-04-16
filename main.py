from pyscript import display, document
import numpy as np
import matplotlib.pyplot as plt

def sample_numpy(e):
    document.getElementById("output").innerHTML = ""

    boxes = np.array(['Mon', 'Tues', 'Wed', 'Thurs', 'Fri', 'Sat', 'Sun'])
    solid_boxes = np.array([4, 2, 3, 4, 7, 3, 1])

    plt.plot(boxes, solid_boxes)

    plt.title("Balls sold at the store")
    plt.xlabel("Days of the Week")
    plt.ylabel("Number of Balls Sold")

    plt.show()