import cv2 
import numpy as np 

# 1. Read the image 
image = cv2.imread("pika.png") 

if image is None:
    print("Error: Image not found!")
    exit()

# 2. display the image
cv2.imshow("Original Image", image)

# 3 save the image
cv2.imwrite("saved_image.jpg",image)

# 4. Read the same image in grayscale
gray_image = cv2.imread("pika.png",cv2.IMREAD_GRAYSCALE)
cv2.imshow("Grayscale Image", gray_image)

#5 split the image into Blue, Green and Red channels
blue, green, red= cv2.split (image)
zeros = np.zeros_like(blue)
cv2.imshow("Blue Channel", cv2.merge([blue,zeros,zeros]))
cv2.imshow("Green Channel", cv2.merge([green,zeros,zeros]))
cv2.imshow("Red Channel", cv2.merge([red,zeros,zeros]))


"""

cv2.imread(path) = Read an image (default = BGR format)

cv2.imshow(window_name, iamge) = Displays in image in window.

cv2.imwrite(filrname,image) = Saves image to disk

cv2.IMREAD_GRAYSCALE = Reads the image in grayscale.

cv2.split(image) = Splits the image into Blue, Green, Red channels.

"""

#Wait until a key is pressed, then closre all windows
cv2.waitKey(0)
cv2.destroyAllWindows()