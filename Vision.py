import cv2
import numpy as np
import matplotlib.pyplot as plt

def detect_chocolate(image_path):
    # Read the image
    image = cv2.imread(image_path)
    if image is None:
        raise Exception("Failed to load the image")
    
    # Convert image to HSV color space
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    
    # Brown color range (for chocolate detection)
    lower_brown = np.array([10, 100, 20])
    upper_brown = np.array([20, 255, 200])
    
    # Create a mask for brown regions
    mask = cv2.inRange(hsv, lower_brown, upper_brown)
    
    # Find contours on the mask
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # Copy of original image for drawing
    result = image.copy()
    
    # Counter for detected chocolates
    chocolate_count = 0
    
    # Process detected contours
    for contour in contours:
        # Filter by area to remove noise
        area = cv2.contourArea(contour)
        if area > 500:  # Minimum area to consider an object a chocolate
            # Draw contour in red
            cv2.drawContours(result, [contour], -1, (0, 0, 255), 2)
            chocolate_count += 1
    
    return image, result, chocolate_count

def show_results(original, processed, count):
    # Convert BGR → RGB for correct visualization
    original_rgb = cv2.cvtColor(original, cv2.COLOR_BGR2RGB)
    processed_rgb = cv2.cvtColor(processed, cv2.COLOR_BGR2RGB)
    
    # Create figure with two images
    plt.figure(figsize=(12, 5))
    
    plt.subplot(121)
    plt.imshow(original_rgb)
    plt.title('Original image')
    plt.axis('off')
    
    plt.subplot(122)
    plt.imshow(processed_rgb)
    plt.title(f'Detected chocolates: {count}')
    plt.axis('off')
    
    plt.tight_layout()
    plt.show()

# Usage example
try:
    image_path = 'chock2.png'  # Replace with your path
    original, processed, count = detect_chocolate(image_path)
    show_results(original, processed, count)
    print(f"Total chocolates detected: {count}")
except Exception as e:
    print(f"Error: {str(e)}")

