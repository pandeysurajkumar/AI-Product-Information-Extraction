import json
import os
from datetime import datetime
from pathlib import Path

import streamlit as st

from services.ai_service import analyze_product
from components.product_form import render_product_form

# ---------------------------------------------------
# Page Configuration
# ---------------------------------------------------
st.set_page_config(
    page_title="VisionCommerce - AI Product Information Extraction",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------
# Directory Setup
# ---------------------------------------------------
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

# ---------------------------------------------------
# E-Commerce Styling Design System (CSS)
# ---------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

/* Background */
.stApp {
    background: linear-gradient(180deg, #F8FAFC 0%, #F1F5F9 100%);
}

/* Main Container Header */
.app-header {
    background: linear-gradient(135deg, #1E1B4B 0%, #312E81 50%, #4338CA 100%);
    padding: 32px 40px;
    border-radius: 20px;
    color: white;
    box-shadow: 0 10px 30px -5px rgba(49, 46, 129, 0.3);
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
}

.app-header::after {
    content: '';
    position: absolute;
    top: -50%;
    right: -10%;
    width: 300px;
    height: 300px;
    background: radial-gradient(circle, rgba(129, 140, 248, 0.25) 0%, transparent 70%);
    border-radius: 50%;
}

.app-header h1 {
    font-size: 32px;
    font-weight: 800;
    margin: 0 0 8px 0;
    color: #FFFFFF !important;
    letter-spacing: -0.5px;
}

.app-header p {
    font-size: 15px;
    color: #E0E7FF;
    margin: 0;
    font-weight: 500;
}

/* Badge styling */
.badge {
    display: inline-block;
    padding: 4px 10px;
    font-size: 11px;
    font-weight: 700;
    border-radius: 6px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 4px;
}

.badge-ai {
    background-color: #D1FAE5;
    color: #065F46;
    border: 1px solid #A7F3D0;
}

.badge-manual {
    background-color: #FEF3C7;
    color: #92400E;
    border: 1px solid #FDE68A;
}

/* Stats Header Card */
.stats-header-card {
    background: #FFFFFF;
    border-radius: 16px;
    padding: 24px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05);
    border: 1px solid #E2E8F0;
}

.stats-header-title {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-weight: 700;
    color: #1E293B;
    margin-bottom: 12px;
}

.confidence-pill {
    background: #EEF2FF;
    color: #4338CA;
    font-size: 12px;
    padding: 4px 12px;
    border-radius: 20px;
    font-weight: 700;
}

.progress-bar-bg {
    background: #E2E8F0;
    height: 10px;
    border-radius: 10px;
    overflow: hidden;
    margin-bottom: 16px;
}

.progress-bar-fill {
    background: linear-gradient(90deg, #10B981 0%, #3B82F6 100%);
    height: 100%;
    border-radius: 10px;
    transition: width 0.5s ease-in-out;
}

.stats-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    text-align: center;
}

.stat-box {
    background: #F8FAFC;
    padding: 12px;
    border-radius: 12px;
    border: 1px solid #F1F5F9;
}

.stat-number {
    font-size: 20px;
    font-weight: 800;
}

.stat-label {
    font-size: 12px;
    color: #64748B;
    font-weight: 600;
}

/* Metric Cards */
.metric-card {
    background: #FFFFFF;
    border-radius: 14px;
    padding: 18px;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.03);
    border: 1px solid #E2E8F0;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.metric-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.08);
}

.metric-title {
    font-size: 12px;
    font-weight: 700;
    color: #64748B;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.metric-value {
    font-size: 24px;
    font-weight: 800;
    color: #0F172A;
    margin: 6px 0;
}

.metric-sub {
    font-size: 12px;
    color: #94A3B8;
    font-weight: 500;
}

/* Storefront Preview Card */
.storefront-card {
    background: #FFFFFF;
    border-radius: 16px;
    padding: 24px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 10px 30px rgba(0,0,0,0.06);
}

.storefront-brand {
    font-size: 11px;
    font-weight: 800;
    color: #4F46E5;
    letter-spacing: 1px;
}

.storefront-title {
    font-size: 20px;
    font-weight: 700;
    color: #111827;
    margin: 4px 0;
}

.storefront-rating {
    color: #F59E0B;
    font-weight: 700;
    margin-bottom: 12px;
}

.storefront-price-box {
    display: flex;
    align-items: baseline;
    gap: 10px;
    margin-bottom: 12px;
}

.storefront-price {
    font-size: 28px;
    font-weight: 800;
    color: #059669;
}

.storefront-mrp {
    font-size: 16px;
    color: #9CA3AF;
    text-decoration: line-through;
}

.storefront-discount {
    background: #FEE2E2;
    color: #DC2626;
    font-size: 11px;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 4px;
}

.storefront-chips {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
}

.chip {
    background: #F3F4F6;
    color: #374151;
    font-size: 11px;
    font-weight: 600;
    padding: 4px 10px;
    border-radius: 20px;
}

/* Streamlit Tab Customization */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    border-radius: 10px !important;
    padding: 10px 20px !important;
    font-weight: 700 !important;
    font-size: 14px !important;
    background-color: #FFFFFF !important;
    border: 1px solid #E2E8F0 !important;
}

.stTabs [aria-selected="true"] {
    background-color: #4338CA !important;
    color: #FFFFFF !important;
    border-color: #4338CA !important;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Sidebar Info & Navigation
# ---------------------------------------------------
with st.sidebar:
    st.markdown("### 🛍️ E-Commerce Hub")
    st.caption("AI-Powered Product Onboarding Portal")

    st.info("""
    **How it Works:**
    1. 📤 Upload packaging image.
    2. 🤖 Vision AI extracts details.
    3. ✏️ Review AI fields vs manual fields.
    4. ⚡ Auto-calculated metrics update live.
    5. 🛒 Preview & save to product catalog.
    """)

    st.markdown("---")
    st.markdown("#### ⚙️ Engine Details")
    st.write("• **Model:** Gemini 2.5 Flash Vision")
    st.write("• **Extraction Mode:** Smart Labeling")
    st.write("• **Calculations:** Real-Time Unit Economics")

    # Output count
    existing_outputs = list(OUTPUT_DIR.glob("*.json"))
    st.markdown(f"**Saved Output Catalog:** `{len(existing_outputs)} Products`")

# ---------------------------------------------------
# App Header
# ---------------------------------------------------
st.markdown("""
<div class="app-header">
    <h1>🛍️ AI Product Extraction & Catalog Hub</h1>
    <p>Seamlessly transform raw packaging images into structured e-commerce product listings with automated calculation engine.</p>
</div>
""", unsafe_allow_html=True)

# Initialize Session State for state persistence
if "extracted_data" not in st.session_state:
    st.session_state.extracted_data = None
if "current_image_path" not in st.session_state:
    st.session_state.current_image_path = None
if "analyzed_filename" not in st.session_state:
    st.session_state.analyzed_filename = None

# ---------------------------------------------------
# Upload Section
# ---------------------------------------------------
st.markdown("### 📤 Step 1: Upload Product Packaging")

uploaded_file = st.file_uploader(
    "Choose product image (JPG, PNG, JPEG)",
    type=["png", "jpg", "jpeg"],
    label_visibility="collapsed"
)

if uploaded_file:

    image_path = UPLOAD_DIR / uploaded_file.name
    with open(image_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Check if this is a newly uploaded image
    if st.session_state.analyzed_filename != uploaded_file.name:
        st.session_state.current_image_path = str(image_path)
        st.session_state.analyzed_filename = uploaded_file.name
        
        # Trigger AI Extraction
        with st.spinner("🤖 Gemini Vision AI is scanning packaging text and fields..."):
            try:
                extracted = analyze_product(str(image_path))
                st.session_state.extracted_data = extracted
                st.toast("✅ Product attributes successfully extracted by AI!", icon="🎉")
            except Exception as e:
                st.error(f"Error during AI analysis: {e}")
                st.session_state.extracted_data = None

# ---------------------------------------------------
# Main Interactive Form & Storefront View
# ---------------------------------------------------
if st.session_state.extracted_data:

    st.markdown("---")
    st.markdown("### 📝 Step 2: Review, Fill & Preview Product Data")

    col_img, col_main = st.columns([1, 2.5], gap="large")

    with col_img:
        st.image(
            st.session_state.current_image_path,
            caption=f"Source Image: {st.session_state.analyzed_filename}",
            use_container_width=True
        )

        st.markdown("#### 🔄 Actions")
        if st.button("🔍 Re-run AI Extraction", use_container_width=True):
            with st.spinner("Re-analyzing image..."):
                try:
                    res = analyze_product(st.session_state.current_image_path)
                    st.session_state.extracted_data = res
                    st.rerun()
                except Exception as ex:
                    st.error(ex)

    with col_main:
        product_result = render_product_form(
            st.session_state.extracted_data,
            image_path=st.session_state.current_image_path
        )

        if product_result:
            # Save product output to output directory
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            brand_slug = (product_result.get("brand") or "product").replace(" ", "_").lower()
            output_filename = OUTPUT_DIR / f"{brand_slug}_{timestamp}.json"

            with open(output_filename, "w", encoding="utf-8") as out_f:
                json.dumps(product_result, out_f, indent=4)
                out_f.write(json.dumps(product_result, indent=4))

            st.success(f"🎉 Product catalog entry successfully saved to `{output_filename}`!")
            st.balloons()
            st.json(product_result)

else:
    st.markdown("""
    <div style="text-align: center; padding: 40px; background: white; border-radius: 16px; border: 2px dashed #CBD5E1; margin-top: 20px;">
        <div style="font-size: 48px; margin-bottom: 10px;">📷</div>
        <h3 style="color: #334155; margin: 0;">No Product Image Uploaded</h3>
        <p style="color: #64748B; margin-top: 5px;">Upload a packaging photo above to automatically extract product data, generate auto-calculated metrics, and preview live e-commerce listing.</p>
    </div>
    """, unsafe_allow_html=True)