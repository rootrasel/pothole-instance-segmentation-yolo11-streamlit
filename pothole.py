import streamlit as st
from ultralytics import YOLO
import numpy as np
from PIL import Image

import utils.transport
import utils.session
# Load model
model = YOLO("model/best.pt")

st.title("🚧 Pothole Detection")
st.write("Upload an image and detect potholes.")

uploaded_file = st.file_uploader("📷 Choose an image", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    img = Image.open(uploaded_file).convert("RGB")
    img_np = np.array(img)

    #st.image(img_np, caption="Uploaded Image", use_container_width=True)

    st.write("🔍 Detecting...")
    results = model.predict(source=img_np, conf=0.2)

    for r in results:
        st.write(f"✅ Detected objects: {len(r.boxes)}")
        im_array = r.plot()
        st.image(im_array, caption="✅ Detection Result", use_container_width=True)
