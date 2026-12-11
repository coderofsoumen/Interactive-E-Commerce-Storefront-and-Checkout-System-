


















# With Frontend [Streamlit ( Web base ) application].


import streamlit as st
import discounts

STORE_CONFIG = ("Tech & Gadget Hub", "INR", 0.18)
store_name, currency, tax_rate = STORE_CONFIG

if "inventory" not in st.session_state:
    st.session_state.inventory = {
        101: {"name": "Wireless Mouse", "price": 499.0, "stock": 10, "category": "Electronics"},
        102: {"name": "Mechanical Keyboard", "price": 2499.0, "stock": 5, "category": "Electronics"},
        103: {"name": "USB-C Cable", "price": 199.0, "stock": 15, "category": "Accessories"},
        104: {"name": "Laptop Stand", "price": 899.0, "stock": 3, "category": "Accessories"}
    }

if "cart" not in st.session_state:
    st.session_state.cart = []

if "used_coupons" not in st.session_state:
    st.session_state.used_coupons = set()

st.title(f"🛒 {store_name}")

st.subheader("1. Product Catalog")
catalog_rows = [
    {
        "ID": item_id,
        "Name": details["name"],
        "Price": f"{currency} {details['price']:.2f}",
        "Stock": details["stock"],
        "Category": details["category"]
    }
    for item_id, details in st.session_state.inventory.items()
]
st.table(catalog_rows)

st.subheader("2. Add Product to Cart")
product_ids = list(st.session_state.inventory.keys())
selected_id = st.selectbox(
    "Select Product",
    product_ids,
    format_func=lambda x: f"{x} - {st.session_state.inventory[x]['name']} ({currency} {st.session_state.inventory[x]['price']})"
)
quantity = st.number_input("Quantity", min_value=1, step=1, value=1)

if st.button("Add to Cart"):
    current_stock = st.session_state.inventory[selected_id]["stock"]
    if quantity > current_stock:
        st.error(f"Insufficient stock! Maximum available: {current_stock}")
    else:
        st.session_state.cart.append({"id": selected_id, "qty": int(quantity)})
        st.session_state.inventory[selected_id]["stock"] -= int(quantity)
        st.success(f"{st.session_state.inventory[selected_id]['name']} added to cart!")
        st.rerun()

st.subheader("3. Checkout & Payment")
if not st.session_state.cart:
    st.info("Your cart is currently empty.")
else:
    subtotal = 0.0
    for item in st.session_state.cart:
        prod = st.session_state.inventory[item["id"]]
        item_total = prod["price"] * item["qty"]
        subtotal += item_total
        st.write(f"- **{prod['name']}** × {item['qty']} = {currency} {item_total:.2f}")

    coupon = st.text_input("Coupon Code (Optional)").strip()
    discounted_total = subtotal

    if coupon:
        if coupon in st.session_state.used_coupons:
            st.warning("You have already used this coupon code!")
        else:
            discounted_total = discounts.apply_coupon(subtotal, coupon)
            if discounted_total < subtotal:
                st.success(f"Coupon applied! Discount: {currency} {subtotal - discounted_total:.2f}")
            else:
                st.error("Invalid or ineligible coupon code!")

    tax = discounted_total * tax_rate
    final_amount = discounted_total + tax

    st.write(f"**Subtotal:** {currency} {discounted_total:.2f}")
    st.write(f"**Tax ({int(tax_rate * 100)}%):** {currency} {tax:.2f}")
    st.markdown(f"### Total Payable: {currency} {final_amount:.2f}")

    payment_method = st.selectbox("Select Payment Method", ["Card", "UPI", "Cash on Delivery (COD)"])

    if st.button("Place Order"):
        if coupon and discounted_total < subtotal:
            st.session_state.used_coupons.add(coupon)
        st.session_state.cart.clear()
        st.success(f"Order placed successfully via {payment_method}! Thank you.")