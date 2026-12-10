import numpy as np
import matplotlib.pyplot as plt
from skimage import io

def setWindowLevel(window, level, img):

    if not isinstance(window, (int, float)) or window < 0:
        raise ValueError('Window mora biti pozitivan int/float!')

    if not isinstance(level, (int, float)) or level < 0:
        raise ValueError('Level mora biti pozitivan int/float!')

    fig = plt.figure()
    plt.imshow(img, vmin = level - window//2, vmax = level+window//2, cmap='gray')
    plt.show()

img = io.imread('/home/luka/faks/osnovi_masinske_vizije/vezbe/termin01/mr_1.png')
setWindowLevel(3000, 2500, img=img)
setWindowLevel(2100, 1450, img=img)


