import streamlit as st
import tensorflow as tf
import numpy as np
import json
from PIL import Image

# App UI
st.set_page_config(page_title="Fish Classifier", page_icon="🐟")
st.title("🐟 Fish Classification App")
st.write("Upload a fish image and let the model classify it!")

# Load model
model = tf.keras.models.load_model("best_mobilenetv2.keras")

# Load class labels
with open("class_indices.json", "r") as f:
    class_indices = json.load(f)
labels = {v: k for k, v in class_indices.items()}

# File upload
uploaded_image = st.file_uploader("Upload a fish image", type=["jpg", "jpeg", "png"])

if uploaded_image:
    image = Image.open(uploaded_image).convert("RGB")
    st.image(image, caption="Uploaded Image", use_column_width=True)

    # Preprocess
    img = image.resize((224, 224))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    # Predict
    preds = model.predict(img_array)
    top_class = np.argmax(preds)
    confidence = float(np.max(preds))

    st.subheader(f"Prediction: **{labels[top_class]}** 🐠")
    st.write(f"Confidence: **{confidence:.2f}**")

    st.progress(confidence)
