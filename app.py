from pathlib import Path

import streamlit as st

from services.ai_service import analyze_product
from components.product_form import render_product_form

# ---------------------------------------------------
# Page Configuration
# ---------------------------------------------------

st.set_page_config(
    page_title="AI Product Information Extraction",
    page_icon="🤖",
    layout="wide"
)

# ---------------------------------------------------
# Upload Folder
# ---------------------------------------------------

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

# ---------------------------------------------------
# Custom CSS
# ---------------------------------------------------

st.markdown("""
<style>

.main{
    background-color:#F5F7FA;
}

.title{
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:white;
}

.subtitle{
    text-align:center;
    color:white;
    margin-bottom:30px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# Title
# ---------------------------------------------------

st.markdown(
    "<div class='title'>🤖 AI Product Information Extraction</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Upload a product image and let Gemini AI automatically extract product information.</div>",
    unsafe_allow_html=True
)

st.divider()

# ---------------------------------------------------
# Upload Image
# ---------------------------------------------------

uploaded_file = st.file_uploader(
    "📤 Upload Product Image",
    type=["png", "jpg", "jpeg"]
)

# ---------------------------------------------------
# Main UI
# ---------------------------------------------------

if uploaded_file:

    left, right = st.columns([1, 1.4])

    with left:

        st.image(
            uploaded_file,
            caption="Uploaded Product",
            use_container_width=True
        )

    with right:

        if st.button(
            "🔍 Analyze Product",
            use_container_width=True
        ):

            image_path = UPLOAD_DIR / uploaded_file.name

            with open(image_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            with st.spinner("🤖 Gemini is analyzing the product..."):

                try:

                    result = analyze_product(str(image_path))

                    st.success("✅ Product Information Extracted Successfully")

                    # Show Professional Form
                    product = render_product_form(result)

                    if product:

                        st.success("🎉 Product Ready")

                        st.write(product)

                except Exception as e:

                    st.error(e)

else:

    st.info("📷 Upload a product image to begin.")