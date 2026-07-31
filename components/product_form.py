import streamlit as st
import json
from services.calc_service import (
    calculate_unit_price,
    calculate_shelf_life,
    calculate_completion_stats,
    parse_number
)

def render_ai_badge(value: str):
    """Renders a sleek badge indicating whether data was extracted by AI or needs manual input."""
    if value and str(value).strip() != "" and str(value).strip().lower() != "n/a":
        st.markdown(
            """<span class='badge badge-ai'>🤖 AI Extracted</span>""",
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            """<span class='badge badge-manual'>✏️ Manual Entry Required</span>""",
            unsafe_allow_html=True
        )


def render_product_form(data, image_path=None):
    """
    Renders an interactive e-commerce product management panel
    with live auto-calculations, AI completeness metrics, and storefront preview.
    """

    data = data or {}

    # Calculate completion stats
    stats = calculate_completion_stats(data)

    # Header Stats Bar
    st.markdown(f"""
    <div class="stats-header-card">
        <div class="stats-header-title">
            <span style="font-size:22px;">📦 Product Information Extraction Panel</span>
            <span class="confidence-pill">Confidence: High ({stats['percentage']}%)</span>
        </div>
        <div class="progress-bar-bg">
            <div class="progress-bar-fill" style="width: {stats['percentage']}%;"></div>
        </div>
        <div class="stats-grid">
            <div class="stat-box">
                <div class="stat-number" style="color:#10B981;">{stats['ai_filled']} / {stats['total']}</div>
                <div class="stat-label">🤖 Auto-Extracted Fields</div>
            </div>
            <div class="stat-box">
                <div class="stat-number" style="color:#F59E0B;">{stats['manual']}</div>
                <div class="stat-label">✏️ Manual Input Needed</div>
            </div>
            <div class="stat-box">
                <div class="stat-number" style="color:#6366F1;">{stats['percentage']}%</div>
                <div class="stat-label">⚡ AI Completeness</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Main Tabs
    tab_form, tab_preview, tab_analytics = st.tabs([
        "📋 Edit Product Details",
        "🛍️ Live Storefront Preview",
        "📊 Auto-Calculated Economics"
    ])

    with tab_form:
        col_left, col_right = st.columns([1, 1], gap="medium")

        with col_left:
            st.markdown("#### 🏷️ General Branding & Category")
            
            # Brand
            render_ai_badge(data.get("brand"))
            brand = st.text_input("Brand Name", value=data.get("brand", ""), key="pf_brand", placeholder="e.g. Nestlé, Nike, Cadbury")

            # Product Name
            render_ai_badge(data.get("product_name"))
            product_name = st.text_input("Product Title / Name", value=data.get("product_name", ""), key="pf_product_name", placeholder="e.g. Milk Chocolate Bar")

            # Category
            render_ai_badge(data.get("category"))
            category = st.text_input("Category", value=data.get("category", ""), key="pf_category", placeholder="e.g. Snacks & Confectionery")

            # Product Type
            render_ai_badge(data.get("product_type"))
            product_type = st.text_input("Product Type", value=data.get("product_type", ""), key="pf_product_type", placeholder="e.g. Chocolate Bar, Packaged Food")

            st.markdown("<hr style='border: 1px dashed #e2e8f0; margin: 20px 0;'>", unsafe_allow_html=True)
            st.markdown("#### 💰 Pricing, Quantity & Metrics")

            # MRP
            render_ai_badge(data.get("mrp"))
            mrp = st.text_input("MRP (Maximum Retail Price)", value=data.get("mrp", ""), key="pf_mrp", placeholder="e.g. ₹150 or $12.99")

            # Weight
            render_ai_badge(data.get("weight"))
            weight = st.text_input("Net Weight / Volume", value=data.get("weight", ""), key="pf_weight", placeholder="e.g. 250g, 1 Litre")

            # Quantity
            render_ai_badge(data.get("quantity"))
            quantity = st.text_input("Pack Quantity / Units", value=data.get("quantity", ""), key="pf_quantity", placeholder="e.g. 1 Pack, 6 units")

        with col_right:
            st.markdown("#### 📅 Manufacturing & Compliance")

            # Mfg Date
            render_ai_badge(data.get("manufacturing_date"))
            manufacturing_date = st.text_input("Manufacturing Date", value=data.get("manufacturing_date", ""), key="pf_mfg_date", placeholder="e.g. 01/2026, DD/MM/YYYY")

            # Expiry Date
            render_ai_badge(data.get("expiry_date"))
            expiry_date = st.text_input("Expiry Date / Best Before", value=data.get("expiry_date", ""), key="pf_expiry_date", placeholder="e.g. 12/2026, DD/MM/YYYY")

            # Batch Number
            render_ai_badge(data.get("batch_number"))
            batch_number = st.text_input("Batch Number", value=data.get("batch_number", ""), key="pf_batch_number", placeholder="e.g. BATCH-2026-X9")

            # Manufacturer
            render_ai_badge(data.get("manufacturer"))
            manufacturer = st.text_input("Manufacturer Details", value=data.get("manufacturer", ""), key="pf_manufacturer", placeholder="e.g. ABC Foods Pvt Ltd")

            st.markdown("<hr style='border: 1px dashed #e2e8f0; margin: 20px 0;'>", unsafe_allow_html=True)
            st.markdown("#### 📐 Ingredients & Product Description")

            # Ingredients
            render_ai_badge(data.get("ingredients"))
            ingredients = st.text_area("Ingredients List", value=data.get("ingredients", ""), height=100, key="pf_ingredients", placeholder="e.g. Sugar, Cocoa Butter, Whole Milk Powder...")

            # Description
            render_ai_badge(data.get("description"))
            description = st.text_area("Product Description", value=data.get("description", ""), height=100, key="pf_description", placeholder="e.g. Rich creamy milk chocolate made from finest cocoa beans...")

    # Calculate real-time derived values based on form input state
    unit_calc = calculate_unit_price(mrp, quantity, weight)
    shelf_calc = calculate_shelf_life(manufacturing_date, expiry_date)

    with tab_analytics:
        st.markdown("### ⚡ Live Auto-Calculated E-Commerce Metrics")
        st.caption("These fields are automatically computed in real-time from extracted and input data without requiring manual entry.")

        m1, m2, m3, m4 = st.columns(4)

        with m1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Unit Price</div>
                <div class="metric-value">₹ {unit_calc['unit_price']}</div>
                <div class="metric-sub">per pack/unit</div>
            </div>
            """, unsafe_allow_html=True)

        with m2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Price / 100g</div>
                <div class="metric-value">₹ {unit_calc['price_per_100g']}</div>
                <div class="metric-sub">normalized unit rate</div>
            </div>
            """, unsafe_allow_html=True)

        with m3:
            rem_str = f"{shelf_calc['days_remaining']} days" if shelf_calc['days_remaining'] is not None else "N/A"
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Shelf Life Remaining</div>
                <div class="metric-value" style="color:{shelf_calc['status_color']};">{rem_str}</div>
                <div class="metric-sub">{shelf_calc['status']}</div>
            </div>
            """, unsafe_allow_html=True)

        with m4:
            total_shelf = f"{shelf_calc['total_days']} days" if shelf_calc['total_days'] is not None else "N/A"
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Total Shelf Life</div>
                <div class="metric-value">{total_shelf}</div>
                <div class="metric-sub">Mfg to Expiry span</div>
            </div>
            """, unsafe_allow_html=True)

    with tab_preview:
        st.markdown("### 🛒 Storefront Customer View")
        st.caption("This is how your listing will look to customers on an e-commerce marketplace.")

        prev_col1, prev_col2 = st.columns([1, 1.5], gap="large")

        with prev_col1:
            if image_path:
                st.image(image_path, use_container_width=True)
            else:
                st.info("📷 Image preview active")

        with prev_col2:
            brand_display = brand if brand else "Brand Name"
            title_display = product_name if product_name else "Sample Product Title"
            cat_display = category if category else "General"
            mrp_num = parse_number(mrp)
            selling_price = round(mrp_num * 0.9, 2) if mrp_num > 0 else 0.0

            st.markdown(f"""
            <div class="storefront-card">
                <div class="storefront-brand">{brand_display.upper()}</div>
                <div class="storefront-title">{title_display}</div>
                <div class="storefront-rating">★★★★★ <span style="color:#6B7280; font-size:13px;">(4.9 • 128 Reviews)</span></div>
                <div class="storefront-price-box">
                    <span class="storefront-price">₹{selling_price if selling_price else mrp_num}</span>
                    {f'<span class="storefront-mrp">₹{mrp_num}</span> <span class="storefront-discount">10% OFF</span>' if mrp_num > 0 else ''}
                </div>
                <div class="storefront-chips">
                    <span class="chip">📦 {weight or 'Standard'}</span>
                    <span class="chip">🏷️ {cat_display}</span>
                    <span class="chip" style="background:#D1FAE5; color:#065F46;">✔ Verified Packaging</span>
                </div>
                <p style="color:#4B5563; font-size:14px; margin-top:12px;">{description if description else 'No description available.'}</p>
                <div style="margin-top:15px; border-top:1px solid #E5E7EB; pt:10px;">
                    <div style="font-size:12px; font-weight:600; color:#374151; margin-bottom:4px;">KEY DETAILS:</div>
                    <ul style="font-size:13px; color:#4B5563; margin-left:-20px; line-height:1.6;">
                        <li><b>Manufacturer:</b> {manufacturer or 'N/A'}</li>
                        <li><b>Batch No:</b> {batch_number or 'N/A'}</li>
                        <li><b>Expiry Date:</b> {expiry_date or 'N/A'} ({shelf_calc['status']})</li>
                        <li><b>Ingredients:</b> {ingredients or 'N/A'}</li>
                    </ul>
                </div>
            </div>
            """, unsafe_allow_html=True)

    # Form Submission & Product Object Building
    st.markdown("<br>", unsafe_allow_html=True)
    btn_c1, btn_c2 = st.columns([1, 1])

    with btn_c1:
        save_clicked = st.button("💾 Save Product & Generate Output", use_container_width=True, type="primary")

    with btn_c2:
        copy_json_clicked = st.button("📋 Format JSON Summary", use_container_width=True)

    product_result = {
        "brand": brand,
        "product_name": product_name,
        "product_type": product_type,
        "category": category,
        "weight": weight,
        "quantity": quantity,
        "manufacturing_date": manufacturing_date,
        "expiry_date": expiry_date,
        "mrp": mrp,
        "batch_number": batch_number,
        "manufacturer": manufacturer,
        "ingredients": ingredients,
        "description": description,
        "calculated_metrics": {
            "unit_price": unit_calc["unit_price"],
            "price_per_100g": unit_calc["price_per_100g"],
            "shelf_life_remaining_days": shelf_calc["days_remaining"],
            "shelf_life_status": shelf_calc["status"],
            "total_shelf_days": shelf_calc["total_days"],
            "ai_completion_percentage": stats["percentage"]
        }
    }

    if copy_json_clicked:
        st.subheader("📄 Product JSON Output")
        st.code(json.dumps(product_result, indent=4), language="json")

    if save_clicked:
        return product_result

    return None