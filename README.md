# 🛒 Tech & Gadget Hub

A web-based e-commerce application built with **Python** and **Streamlit**.

## 📸 Screenshots

### Web Interface
![Web Interface](assets/app_preview.png)

### Code Workspace
![Code Workspace](assets/code_preview.png)

## ✨ Features

* **Product Catalog:** Displays products (Wireless Mouse, Mechanical Keyboard, USB-C Cable, Laptop Stand) with ID, price in `INR`, available stock, and category.
* **Add to Cart:** Lets users select a product and quantity, checking stock availability before updating the cart and inventory.
* **Coupon Discounts (`discounts.py`):**
  * `SAVE10`: Applies a 10% discount on the subtotal.
  * `FLAT50`: Applies a flat `INR 50.00` discount on orders of `INR 200.00` or more.
  * Prevents reusing already applied coupons within the same session.
* **Checkout & Billing:** Calculates the discounted subtotal, adds `18%` tax, displays the total payable amount, and supports `Card`, `UPI`, and `Cash on Delivery (COD)` payment options.

## 📂 Project Structure

```text
Ecommerce_project/
├── main.py             # Main Streamlit frontend application
├── discounts.py        # Custom module for coupon validation and discount calculation
├── assets/
│   ├── app_preview.png
│   └── code_preview.png
└── README.md
```

## 🚀 How to Run

1. **Install Streamlit:**
   ```bash
   pip install streamlit
   ```

2. **Run the application:**
   ```bash
   streamlit run main.py
   ```