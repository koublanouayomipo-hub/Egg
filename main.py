import streamlit as st
import datetime
from PIL import Image
import os

# Page configuration - OPTIMIZED FOR MOBILE
st.set_page_config(
    page_title="Golden Yolk Farms Calculator",
    page_icon="🥚",
    layout="centered",
    initial_sidebar_state="collapsed",
    menu_items=None
)

# =========================================
# CUSTOM CSS - MODERN & PROFESSIONAL
# =========================================
st.markdown("""
<style>
    /* MAIN BACKGROUND - PURE WHITE */
    .stApp {
        background-color: #FFFFFF !important;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    /* Main content area */
    .main .block-container {
        background: #FFFFFF;
        border-radius: 16px;
        padding: 2rem;
        margin: 1rem auto;
        max-width: 900px;
        box-shadow: 0 6px 20px rgba(183, 135, 11, 0.1);
        border: 1px solid #F8F8F8;
    }
    
    /* MOBILE OPTIMIZATION */
    @media (max-width: 768px) {
        .main .block-container {
            padding: 1.2rem;
            margin: 0.5rem;
            border-radius: 12px;
        }
        
        .business-name {
            font-size: 1.9rem !important;
        }
        
        .business-tagline {
            font-size: 1.1rem !important;
        }
        
        .contact-card {
            padding: 0.8rem !important;
        }
    }
    
    /* HEADER SECTION */
    .header-section {
        text-align: center;
        padding: 1.5rem 0;
        margin-bottom: 1.5rem;
        border-bottom: 3px solid #FFD166;
    }
    
    .business-name {
        color: #8B4513;
        font-weight: 800;
        font-size: 2.5rem;
        margin: 0.5rem 0;
        letter-spacing: 0.5px;
    }
    
    .business-tagline {
        color: #D4A017;
        font-size: 1.3rem;
        margin: 0.5rem 0 1rem 0;
        font-weight: 500;
    }
    
    .delivery-badge {
        display: inline-block;
        background: linear-gradient(135deg, #4CAF50 0%, #2E7D32 100%);
        color: white;
        padding: 0.4rem 1rem;
        border-radius: 20px;
        font-size: 0.9rem;
        font-weight: 600;
        margin-top: 0.5rem;
    }
    
    /* CONTACT SECTION - CORRECTED & IMPROVED */
    .contact-section {
        background: #FFF9F0;
        border-radius: 12px;
        padding: 1.2rem;
        margin: 1.5rem 0;
        border: 2px solid #FFE082;
        box-shadow: 0 3px 10px rgba(255, 209, 102, 0.1);
    }
    
    .contact-title {
        color: #8B4513;
        font-size: 1.2rem;
        font-weight: 700;
        text-align: center;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0.5rem;
    }
    
    .contact-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 1rem;
    }
    
    .contact-card {
        background: white;
        border-radius: 10px;
        padding: 1rem;
        text-align: center;
        border: 1px solid #FFD166;
        transition: transform 0.2s, box-shadow 0.2s;
    }
    
    .contact-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 5px 15px rgba(255, 209, 102, 0.15);
    }
    
    .contact-icon {
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }
    
    .contact-label {
        color: #8B4513;
        font-weight: 600;
        font-size: 0.9rem;
        margin-bottom: 0.3rem;
    }
    
    .contact-value {
        color: #5D4037;
        font-size: 0.95rem;
        font-weight: 500;
        line-height: 1.4;
    }
    
    /* Mobile responsive for contact grid */
    @media (max-width: 768px) {
        .contact-grid {
            grid-template-columns: 1fr;
            gap: 0.8rem;
        }
        
        .contact-card {
            padding: 0.8rem;
        }
    }
    
    /* FORM SECTION */
    .form-section {
        background: #FFFFFF;
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1.5rem 0;
        border: 2px solid #E0E0E0;
    }
    
    /* TOTAL DISPLAY */
    .total-section {
        background: linear-gradient(135deg, #06D6A0 0%, #06A67E 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1.5rem 0;
        border: 2px solid #059669;
        text-align: center;
    }
    
    /* BUTTONS */
    .stButton > button {
        background: linear-gradient(135deg, #FFD166 0%, #FFB347 100%);
        color: #8B4513;
        border: none;
        border-radius: 10px;
        padding: 0.7rem 1.5rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s;
        width: 100%;
        border: 2px solid #FFC107;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(255, 209, 102, 0.3);
        background: linear-gradient(135deg, #FFC107 0%, #FF9800 100%);
    }
    
    /* DANGER BUTTON */
    .danger-button {
        background: linear-gradient(135deg, #FF6B6B 0%, #EE5A5A 100%) !important;
        border: 2px solid #D32F2F !important;
    }
    
    /* INPUT FIELDS */
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input {
        background: #FFFFFF;
        border: 2px solid #E0E0E0;
        border-radius: 8px;
        font-size: 1rem;
        padding: 0.5rem 0.75rem;
    }
    
    .stTextInput > div > div > input:focus,
    .stNumberInput > div > div > input:focus {
        border-color: #FFD166;
        box-shadow: 0 0 0 2px rgba(255, 209, 102, 0.2);
    }
    
    /* ORDER ITEMS */
    .order-item {
        background: #FFF9F0;
        border-radius: 8px;
        padding: 0.8rem;
        margin: 0.5rem 0;
        border: 1px solid #FFE082;
    }
    
    /* FOOTER */
    .footer-section {
        background: linear-gradient(135deg, #FFF9F0 0%, #FFECB3 100%);
        padding: 1.5rem;
        border-radius: 12px;
        margin-top: 2rem;
        border: 2px solid #FFD166;
        text-align: center;
    }
    
    /* REMOVE STREAMLIT ELEMENTS */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display: none;}
    
    /* SCROLLBAR */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #FFF9F0;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #FFD166;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #FFB347;
    }
</style>
""", unsafe_allow_html=True)

# =========================================
# INITIALIZE SESSION STATE
# =========================================
if 'items' not in st.session_state:
    st.session_state['items'] = []
if 'grand_total' not in st.session_state:
    st.session_state['grand_total'] = 0
if 'invoice_number' not in st.session_state:
    st.session_state['invoice_number'] = 1001

# =========================================
# HEADER SECTION
# =========================================
st.markdown("<div class='header-section'>", unsafe_allow_html=True)

# Try to load logo
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    try:
        logo_paths = ["logo.png", "logo.jpg", "logo.jpeg", "Logo.png"]
        logo_found = False
        
        for logo_path in logo_paths:
            try:
                if os.path.exists(logo_path):
                    logo = Image.open(logo_path)
                    logo.thumbnail((140, 140))
                    st.image(logo, width=140)
                    logo_found = True
                    break
            except:
                continue
        
        if not logo_found:
            st.markdown("""
            <div style="width: 140px; height: 140px; background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%); 
                        border-radius: 50%; display: flex; align-items: center; justify-content: center; 
                        border: 4px solid #B8860B; margin: 0 auto;">
                <span style="color: #8B4513; font-weight: bold; font-size: 56px;">🥚</span>
            </div>
            """, unsafe_allow_html=True)
    except:
        st.markdown("""
        <div style="width: 140px; height: 140px; background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%); 
                    border-radius: 50%; display: flex; align-items: center; justify-content: center; 
                    border: 4px solid #B8860B; margin: 0 auto;">
            <span style="color: #8B4513; font-weight: bold; font-size: 56px;">🥚</span>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<h1 class='business-name'>GOLDEN YOLK FARMS</h1>", unsafe_allow_html=True)
st.markdown("<p class='business-tagline'>Premium Quality Fresh Eggs</p>", unsafe_allow_html=True)
st.markdown("<div class='delivery-badge'>📍 Fresh Daily Delivery Available</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# =========================================
# CORRECTED CONTACT SECTION - NO TYPOS
# =========================================
st.markdown("<div class='contact-section'>", unsafe_allow_html=True)
st.markdown("<div class='contact-title'>📞 Contact Information</div>", unsafe_allow_html=True)

# Contact grid with CORRECTED information
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class='contact-card'>
        <div class='contact-icon'>📱</div>
        <div class='contact-label'>PHONE</div>
        <div class='contact-value'>+234 803 348 9052</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='contact-card'>
        <div class='contact-icon'>📧</div>
        <div class='contact-label'>EMAIL</div>
        <div class='contact-value'>oladunniokuneye@yahoo.com</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class='contact-card'>
        <div class='contact-icon'>🕒</div>
        <div class='contact-label'>BUSINESS HOURS</div>
        <div class='contact-value'>Open 24 Hours</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# =========================================
# ORDER FORM SECTION
# =========================================
st.markdown("<div class='form-section'>", unsafe_allow_html=True)

st.markdown("### 📝 Add Item to Order")

with st.form(key='item_form', clear_on_submit=True):
    item = st.text_input(
        "**Item Description**", 
        placeholder="e.g., Large Eggs Tray (30 pieces)",
        help="Enter the name of the item"
    )
    
    col1, col2 = st.columns(2)
    with col1:
        quantity = st.number_input(
            "**Quantity**", 
            min_value=1.0, 
            step=1.0, 
            value=1.0, 
            format="%.0f",
            help="Number of units"
        )
    with col2:
        price = st.number_input(
            "**Price (₦)**", 
            min_value=0.0, 
            value=1800.0, 
            step=100.0, 
            format="%.2f",
            help="Price per unit in Naira"
        )
    
    submit_button = st.form_submit_button(
        label='➕ ADD TO ORDER', 
        use_container_width=True,
        type="primary"
    )

st.markdown("</div>", unsafe_allow_html=True)

# Handle form submission
if submit_button:
    if item.strip() == "":
        st.error("⚠️ Please enter an item name.")
    elif price <= 0:
        st.error("⚠️ Please enter a valid price.")
    else:
        total = price * quantity
        st.session_state['items'].append({
            "name": item, 
            "quantity": quantity,
            "price": price,
            "total": total
        })
        st.session_state['grand_total'] += total
        st.success(f"✅ **{item}** × **{quantity:.0f}** = **₦{total:,.2f}**")
        st.rerun()

# =========================================
# ORDER ITEMS DISPLAY
# =========================================
if st.session_state['items']:
    st.markdown("### 📋 Current Order")
    
    # Display each item in a nice card
    for i, itm in enumerate(st.session_state['items']):
        col1, col2, col3, col4 = st.columns([3, 1, 2, 1])
        
        with col1:
            st.markdown(f"**{itm['name']}**")
            st.caption(f"₦{itm['price']:,.2f} per unit")
        
        with col2:
            st.markdown(f"**Qty:** {itm['quantity']:.0f}")
        
        with col3:
            st.markdown(f"**Total:** ₦{itm['total']:,.2f}")
        
        with col4:
            if st.button("🗑️", key=f"delete_{i}", help="Remove this item"):
                st.session_state['grand_total'] -= itm['total']
                st.session_state['items'].pop(i)
                st.rerun()
        
        st.markdown("---")
    
    # Summary Statistics
    items_count = len(st.session_state['items'])
    
    # GRAND TOTAL DISPLAY
    st.markdown("<div class='total-section'>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown(f"<h3 style='color: white; margin: 0;'>ORDER SUMMARY</h3>", unsafe_allow_html=True)
        st.markdown(f"<p style='color: white; opacity: 0.9; margin: 0.5rem 0;'>{items_count} Item(s)</p>", unsafe_allow_html=True)
        st.markdown(f"<h1 style='color: white; margin: 0;'>₦{st.session_state['grand_total']:,.2f}</h1>", unsafe_allow_html=True)
        st.markdown(f"<p style='color: white; opacity: 0.8; margin: 0.5rem 0; font-size: 0.9rem;'>Total Amount</p>", unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # =========================================
    # INVOICE ACTIONS
    # =========================================
    st.markdown("### 🛠️ Invoice & Order Actions")
    
    # First row of actions
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🖨️ PRINT INVOICE", use_container_width=True, help="Generate printable invoice"):
            st.session_state['invoice_number'] += 1
            st.success(f"**Invoice #{st.session_state['invoice_number']}** is ready for printing!")
    
    with col2:
        if st.button("📧 EMAIL INVOICE", use_container_width=True, help="Send invoice via email"):
            st.info("📧 Invoice would be emailed to customer")
    
    with col3:
        if st.button("🔄 NEW ORDER", use_container_width=True, help="Start a fresh order"):
            st.session_state['items'] = []
            st.session_state['grand_total'] = 0
            st.session_state['invoice_number'] += 1
            st.rerun()
    
    # Second row of actions
    col4, col5 = st.columns([2, 1])
    
    with col4:
        # Generate invoice content
        invoice_content = f"""GOLDEN YOLK FARMS - INVOICE #{st.session_state['invoice_number']}
{'='*60}
Date: {datetime.datetime.now().strftime('%d %B %Y')}
Time: {datetime.datetime.now().strftime('%I:%M %p')}
Invoice No: GYF-{st.session_state['invoice_number']:04d}

{'='*60}
ORDER DETAILS:
{'='*60}
ITEM DESCRIPTION                QTY    PRICE (₦)    TOTAL (₦)
{'-'*60}
"""
        
        for idx, item in enumerate(st.session_state['items'], 1):
            item_name = item['name'][:30] + "..." if len(item['name']) > 30 else item['name']
            invoice_content += f"{idx:2d}. {item_name:<30} {item['quantity']:3.0f}   {item['price']:>10,.2f}   {item['total']:>12,.2f}\n"
        
        invoice_content += f"{'='*60}\n"
        invoice_content += f"SUBTOTAL: {'₦{:>15,.2f}'.format(st.session_state['grand_total'])}\n"
        invoice_content += f"TOTAL ITEMS: {items_count}\n"
        invoice_content += f"{'='*60}\n"
        invoice_content += "Thank you for choosing Golden Yolk Farms!\n"
        invoice_content += "Your satisfaction is our priority.\n\n"
        invoice_content += "Contact Information:\n"
        invoice_content += "Phone: +234 803 348 9052\n"
        invoice_content += "Email: oladunniokuneye@yahoo.com\n"
        invoice_content += "Hours: Open 24 Hours\n"
        invoice_content += f"{'='*60}\n"
        
        st.download_button(
            label="📥 DOWNLOAD INVOICE (TXT)",
            data=invoice_content,
            file_name=f"GoldenYolk_Invoice_{st.session_state['invoice_number']}.txt",
            mime="text/plain",
            use_container_width=True,
            help="Download invoice as text file"
        )
    
    with col5:
        if st.button("⚠️ CLEAR ALL", 
                    use_container_width=True, 
                    type="secondary",
                    help="Remove all items from order"):
            st.session_state['items'] = []
            st.session_state['grand_total'] = 0
            st.rerun()

else:
    # EMPTY STATE
    st.info("📝 **Your order is currently empty.**")
    
    st.markdown("---")
    
    st.markdown("""
    ### 🚀 **Getting Started Guide**
    
    **How to create an order:**
    1. **Enter** the item name in the description field
    2. **Specify** the quantity needed
    3. **Set** the price per unit in Naira (₦)
    4. **Click** the **'ADD TO ORDER'** button
    
    **After adding items:**
    - Review your order in the summary section
    - Remove items if needed using the 🗑️ button
    - Print, email, or download your invoice
    - Start a new order when complete
    
    **💡 Tip:** You can add multiple items to build a complete invoice.
    """)
    
    st.markdown("---")

# =========================================
# FOOTER SECTION
# =========================================
st.markdown("<div class='footer-section'>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("**📍 Location**")
    st.markdown("<small>Lagos, Nigeria</small>", unsafe_allow_html=True)

with col2:
    st.markdown("**🥚 Quality Promise**")
    st.markdown("<small>Farm Fresh Eggs</small>", unsafe_allow_html=True)

with col3:
    st.markdown("**🚚 Delivery**")
    st.markdown("<small>Same Day Available</small>", unsafe_allow_html=True)

st.markdown("---")
st.markdown("<h4 style='color: #8B4513; margin: 0.5rem 0;'>Golden Yolk Farms</h4>", unsafe_allow_html=True)
st.markdown("<p style='color: #8B4513; opacity: 0.8; margin: 0.5rem 0; font-size: 0.9rem;'>Premium Quality • Fresh Daily • Reliable Delivery</p>", unsafe_allow_html=True)
st.markdown("<p style='color: #8B4513; opacity: 0.6; font-size: 0.8rem; margin: 0;'>© 2024 Golden Yolk Farms. All rights reserved.</p>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)