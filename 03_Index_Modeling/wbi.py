import cv2
import matplotlib.pyplot as plt
import numpy as np
import PIL.Image as img

im = img.open('c:/temp/wbi.tif')
nda = np.array(im)
w_min = np.nanmin(im)
w_max = np.nanmax(im)
wbi = (nda-w_min)/(w_max-w_min)*255
retval, result = cv2.threshold(wbi, 155, 255, cv2.THRESH_BINARY)
plt.imshow(result)
plt.title('Threshold 155/255')
plt.savefig('c:/temp/155.png')

gauss = cv2.GaussianBlur(wbi, (5,5), cv2.BORDER_DEFAULT)
retval, result = cv2.threshold(gauss, 150, 255, cv2.THRESH_BINARY)
plt.imshow(result)
plt.title('Threshold 150/255 with 5x5 GF')
plt.savefig('c:/temp/150GF.png')