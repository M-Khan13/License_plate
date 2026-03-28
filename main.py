import cv2
import pytesseract

# Set Tesseract path (Mac)
pytesseract.pytesseract.tesseract_cmd = r'/opt/homebrew/bin/tesseract'

# Read image
img = cv2.imread('images/Cars402.png')

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Show original image
cv2.imshow("Original", img)

# Show grayscale image
cv2.imshow("Grayscale", gray)

cv2.waitKey(0)
cv2.destroyAllWindows()

# Apply threshold
_, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

# Show threshold image
cv2.imshow("Threshold", thresh)