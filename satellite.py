import cv2
import matplotlib.pyplot as plt

img = cv2.imread("images/telstar.jpg", 0)
edges = cv2.Canny(img, 30, 60)

plt.suptitle('Telstar Satellite Analysis')
plt.subplot(1,2,1);
plt.imshow(img, cmap='gray');
plt.title('Original Image');
plt.subplot(1,2,2);
plt.imshow(edges, cmap='gray');
plt.title('Edge Image');
plt.show()
