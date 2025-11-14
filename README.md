<div align="center">

# 🍫 Chocolate Detection Using OpenCV  
### *Color Segmentation · Contour Analysis · Computer Vision Basics*

</div>

## 📌 Overview
This project demonstrates how to detect **chocolate pieces in an image** using classical computer vision techniques — without machine learning or neural networks.  
The approach is based on:

- HSV color segmentation  
- binary masking  
- contour detection  
- filtering by area  
- visualization of detected objects  

It is a simple yet effective real-world example of using OpenCV for object detection based on color.

---

## 🧠 How the Detection Works

### 1. **Image loading**
The program reads the input image in BGR format.

### 2. **Conversion to HSV**
HSV color space allows easier color-based segmentation.

### 3. **Brown color mask**
A specific HSV color interval is selected to detect chocolate regions:


## ▶️ Usage
Install requirements:

```bash
pip install opencv-python numpy matplotlib
