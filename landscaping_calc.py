import streamlit as st
import pandas as pd

# --- CONFIGURATION ---
st.set_page_config(
    page_title="Topdressing Sand & Mulch Calculator | Free Landscape Tool",
    page_icon="🚜",
    layout="centered",
    initial_sidebar_state="collapsed",
    menu_items={
        'Get Help': 'https://www.linkedin.com/in/your-profile',
        'Report a bug': "mailto:your-email@gmail.com",
        'About': "# The Best Free Landscape Material Calculator"
    }
)

# --- STYLE ---
st.markdown("""
<style>
    .result-box { background-color: #e8f5e9; padding: 20px; border-radius: 10px; text-align: center; border: 2px solid #4CAF50; }
    .metric-label { font-size: 16px; color: #555; }
    .metric-value { font-size: 28px; font-weight: bold; color: #2E7D32; }
</style>
""", unsafe_allow_html=True)

# --- HEADER ---
st.title("🚜 Landscape Material Calculator")
st.markdown("Calculate exactly how much Sand, Mulch, or Stone you need for your project.")
st.divider()

# --- INPUTS ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Measure Area")
    length = st.number_input("Length (feet)", min_value=0.0, value=20.0, step=1.0)
    width = st.number_input("Width (feet)", min_value=0.0, value=15.0, step=1.0)
    
with col2:
    st.subheader("2. Select Material")
    material = st.selectbox("Material Type", [
        "Mulch (Bark/Wood Chips)",
        "Sand (Topdressing/Pavers)", 
        "Gravel / Crushed Stone",
        "Topsoil (Dirt)"
    ])
    depth = st.slider("Depth needed (inches)", 0.5, 12.0, 3.0, step=0.5)

# --- CALCULATIONS ---
# 1. Calculate Area & Volume
area_sqft = length * width
volume_cu_ft = area_sqft * (depth / 12)
volume_cu_yards = volume_cu_ft / 27

# 2. Calculate Weight (Estimated Density)
# Densities (approx lbs per cubic yard)
densities = {
    "Mulch (Bark/Wood Chips)": 800,
    "Sand (Topdressing/Pavers)": 2700,
    "Gravel / Crushed Stone": 2800,
    "Topsoil (Dirt)": 2200
}

weight_lbs = volume_cu_yards * densities[material]
weight_tons = weight_lbs / 2000

# --- RESULTS ---
st.divider()
st.subheader("📦 You Need to Buy:")

c1, c2, c3 = st.columns(3)

# Custom HTML metrics for better look
c1.markdown(f"""
<div class="result-box">
    <div class="metric-label">Cubic Yards</div>
    <div class="metric-value">{volume_cu_yards:.2f} yd³</div>
</div>
""", unsafe_allow_html=True)

c2.markdown(f"""
<div class="result-box">
    <div class="metric-label">Estimated Weight</div>
    <div class="metric-value">{weight_tons:.2f} Tons</div>
</div>
""", unsafe_allow_html=True)

c3.markdown(f"""
<div class="result-box">
    <div class="metric-label">Coverage Area</div>
    <div class="metric-value">{area_sqft:,.0f} sq ft</div>
</div>
""", unsafe_allow_html=True)

# --- BAG CALCULATOR (For Homeowners) ---
st.write("")
st.info(f"🛒 Buying by the bag? You need approx **{volume_cu_ft / 2:.0f} bags** (if 2 cubic ft per bag).")

# --- MONETIZATION (The "Money" Part) ---
st.divider()
st.subheader("🛠️ Recommended Tools for this Job")

# Dynamic recommendations based on material
if "Sand" in material:
    st.write("For Sand Topdressing, you need a **Leveling Rake** to get it flat.")
    st.link_button("👉 Buy the #1 Rated Landzie Leveling Rake", "https://amzn.to/3M2VrFU") 
elif "Mulch" in material:
    st.write("Don't break your back. Use a **Gorilla Dump Cart**.")
    st.link_button("👉 See the Gorilla Cart (Best Seller)", "https://amzn.to/4rmAJ3Q")
else:
    st.write("Moving heavy stone? You need a **Commercial Grade Shovel**.")
    st.link_button("👉 Buy Bully Tools Square Shovel (USA Made)", "https://amzn.to/4ivjA4e")

# --- DISCLAIMER ---
st.caption("---")
st.caption("Density estimates are averages. Moisture content can affect weight. Always order 5-10% extra.")
