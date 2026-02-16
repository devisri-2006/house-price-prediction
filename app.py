import streamlit as st
import pickle
import numpy as np
import os

# Load model
model = pickle.load(open("model.pkl", "rb"))

# Page config
st.set_page_config(page_title="House Price & Planning", page_icon="🏠", layout="centered")

# Background image + animations
st.markdown("""
<style>
.stApp {
    background-image: url("https://images.unsplash.com/photo-1568605114967-8130f3a36994");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

/* Dark overlay */
.stApp::before {
    content: "";
    position: fixed;
    inset: 0;
    background: rgba(0,0,0,0.65);
    z-index: -1;
}

/* Glass card */
.card {
    background: rgba(255, 255, 255, 0.15);
    padding: 30px;
    border-radius: 20px;
    backdrop-filter: blur(10px);
    box-shadow: 0 10px 40px rgba(0,0,0,0.5);
    animation: float 4s ease-in-out infinite;
}

/* Floating animation */
@keyframes float {
    0% { transform: translateY(0px); }
    50% { transform: translateY(-10px); }
    100% { transform: translateY(0px); }
}

/* Text colors */
h1, h3, h4, label, .stMarkdown, .stText {
    color: #ffffff !important;
}

/* Button styling */
div.stButton > button {
    background: linear-gradient(45deg, #00ffcc, #00ccff);
    color: #000;
    font-weight: bold;
    border-radius: 12px;
    padding: 10px 16px;
    transition: 0.3s;
}
div.stButton > button:hover {
    transform: scale(1.08);
}

/* Result animation */
.result {
    color: #00ffcc;
    font-size: 24px;
    font-weight: bold;
    text-align: center;
    margin-top: 20px;
    animation: fadeIn 0.8s ease-in-out;
}
@keyframes fadeIn {
    from {opacity: 0; transform: translateY(16px);}
    to {opacity: 1; transform: translateY(0);}
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown("<h1 style='text-align:center;'>🏠 House Price & Planning</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align:center;'>Enter details to predict price & get sample plan</h3>", unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="card">', unsafe_allow_html=True)

    area = st.number_input("🏡 Area (sqft)", min_value=100.0, step=50.0)
    bedrooms = st.number_input("🛏 Bedrooms", min_value=1, step=1)
    bathrooms = st.number_input("🚿 Bathrooms", min_value=1, step=1)

    if st.button("✨ Predict Price & Show Plan"):
        try:
            prediction = model.predict([[area, bedrooms, bathrooms]])
            price = float(prediction[0])

            st.markdown(
                f"<div class='result'>💰 Predicted Price: ₹ {price:,.2f}</div>",
                unsafe_allow_html=True
            )

            # Planning Structure
            st.markdown("## 🏗 Suggested House Planning Structure")

            if bedrooms == 1:
                plan = "1 BHK Plan"
                rooms = ["Living Room", "1 Bedroom", "1 Bathroom", "Kitchen"]
                image_path = "images/1bhk.png"
            elif bedrooms == 2:
                plan = "2 BHK Plan"
                rooms = ["Living Room", "2 Bedrooms", "2 Bathrooms", "Kitchen", "Balcony"]
                image_path = "images/2bhk.png"
            else:
                plan = "3 BHK Plan"
                rooms = ["Living Room", "3 Bedrooms", "2 Bathrooms", "Kitchen", "Dining", "Balcony"]
                image_path = "images/3bhk.png"

            st.success(f"🏠 Recommended Plan: **{plan}**")

            st.write("### 🛋 Rooms Included:")
            for r in rooms:
                st.write("✅", r)

            # Show plan image (LOCAL)
            if os.path.exists(image_path):
                st.image(image_path, caption=f"{plan} - Sample Layout", use_container_width=True)
            else:
                st.error(f"Image not found: {image_path}")

            # Area suggestion
            builtup = int(area * 0.85)
            st.info(f"📐 Suggested Built-up Area: **{builtup} sqft**")

        except Exception as e:
            st.error(f"Error: {e}")

    st.markdown('</div>', unsafe_allow_html=True)
