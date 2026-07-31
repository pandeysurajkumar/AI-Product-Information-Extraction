import streamlit as st


def ai_label(value):
    if value:
        st.success("🤖 AI Filled")
    else:
        st.warning("⚠ Manual Entry Required")


def render_product_form(data):

    st.markdown("---")
    st.subheader("📦 Product Information")

    left, right = st.columns(2)

    # ---------------- LEFT ----------------

    with left:

        ai_label(data.get("brand"))

        brand = st.text_input(
            "Brand",
            value=data.get("brand", "")
        )

        ai_label(data.get("product_name"))

        product_name = st.text_input(
            "Product Name",
            value=data.get("product_name", "")
        )

        ai_label(data.get("product_type"))

        product_type = st.text_input(
            "Product Type",
            value=data.get("product_type", "")
        )

        ai_label(data.get("category"))

        category = st.text_input(
            "Category",
            value=data.get("category", "")
        )

        ai_label(data.get("weight"))

        weight = st.text_input(
            "Weight",
            value=data.get("weight", "")
        )

        ai_label(data.get("quantity"))

        quantity = st.text_input(
            "Quantity",
            value=data.get("quantity", "")
        )

    # ---------------- RIGHT ----------------

    with right:

        ai_label(data.get("manufacturing_date"))

        manufacturing_date = st.text_input(
            "Manufacturing Date",
            value=data.get("manufacturing_date", "")
        )

        ai_label(data.get("expiry_date"))

        expiry_date = st.text_input(
            "Expiry Date",
            value=data.get("expiry_date", "")
        )

        ai_label(data.get("mrp"))

        mrp = st.text_input(
            "MRP",
            value=data.get("mrp", "")
        )

        ai_label(data.get("batch_number"))

        batch_number = st.text_input(
            "Batch Number",
            value=data.get("batch_number", "")
        )

        ai_label(data.get("manufacturer"))

        manufacturer = st.text_input(
            "Manufacturer",
            value=data.get("manufacturer", "")
        )

    st.markdown("---")

    ai_label(data.get("ingredients"))

    ingredients = st.text_area(
        "Ingredients",
        value=data.get("ingredients", ""),
        height=180
    )

    ai_label(data.get("description"))

    description = st.text_area(
        "Description",
        value=data.get("description", ""),
        height=140
    )

    st.markdown("---")

    if st.button("💾 Save Product", use_container_width=True):

        product = {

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

            "description": description

        }

        return product

    return None