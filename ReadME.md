# 🕳️ Pothole Instance Segmentation using YOLOv8 + Streamlit

This project detects **potholes** in road images and videos using **YOLOv8 Instance Segmentation**, and visualizes the results using a simple **Streamlit web interface**.

<br/>

## 📸 Sample Output
![pothole_detection](![alt text](image-2.png))
#![alt text](image-1.png)

<br/>

## 🚀 Features
- ✅ Trained with YOLOv8-SEG for instance segmentation
- ✅ Detects potholes from image, video, or webcam
- ✅ Clean UI with Streamlit
- ✅ Upload, preview, and download segmented output
- ✅ Optional confidence threshold slider

<br/>

## 🧠 Model Info

- **Model**: YOLOv8 (Instance Segmentation)
- **Framework**: Ultralytics YOLOv8
- **Backbone**: Pretrained COCO weights (fine-tuned on pothole dataset)

<br/>

## Required Packages
```bash
pip install ultralytics streamlit opencv-python Pillow numpy
```

## 🛠️ Installation

```bash
git clone https://github.com/raselsarker69/pothole-instance-segmentation-yolo11-streamlit.git
cd pothole-instance-segmentation-yolo11-streamlit
pip install -r requirements.txt
```

## ▶️ Run the App
```bash
streamlit run pothole.py
```

