# 🐟 Fish Classification App

This project is a **Deep Learning--based Fish Classification Web App**
built using **TensorFlow**, **Keras**, and **Streamlit**.\
It allows users to upload an image of a fish and get a predicted species
using a trained MobileNetV2 model.

------------------------------------------------------------------------

## 📌 Features

-   Upload a fish image (`.jpg`, `.jpeg`, `.png`)
-   Preprocessing using MobileNetV2 input pipeline
-   Real‑time prediction display
-   Displays:
    -   Predicted fish species\
    -   Confidence score\
    -   Progress bar visualization\
-   Simple and clean Streamlit UI

------------------------------------------------------------------------

## 🧠 Model Details

-   Architecture: **MobileNetV2**
-   Input Size: **224 × 224 RGB**
-   Framework: **TensorFlow / Keras**
-   Model file: `best_mobilenetv2.keras`
-   Class labels loaded from: `class_indices.json`

------------------------------------------------------------------------

## 📁 Project Structure

    ├── app.py
    ├── best_mobilenetv2.keras
    ├── class_indices.json
    └── README.md

------------------------------------------------------------------------

## 🚀 How to Run Locally

### 1️⃣ Install Dependencies

``` bash
pip install streamlit tensorflow pillow numpy
```

### 2️⃣ Run the App

``` bash
streamlit run app.py
```

### 3️⃣ Upload a Fish Image

Visit the Streamlit page that opens and select any fish image.\
The model will classify it instantly!

------------------------------------------------------------------------

## 📜 License

This project is created for learning and academic purposes.\
Feel free to modify or extend it.

------------------------------------------------------------------------

## 🙌 Author

Developed by **Monalisha**.
