import streamlit as st

# 1. Page Configuration for Mobile
st.set_page_config(page_title="BA Real Estate Pro", layout="centered")

# 2. Branding Header (Direct from your GitHub)
st.image("https://raw.githubusercontent.com/coog824/re-calculator/main/BA.jpeg", width=120)
st.title("BA Real Estate Pro-Calc")

# 3. Create Tabs
tab1, tab2, tab3 = st.tabs(["🏡 Seller Net", "🔑 Buyer Payment", "🛠️ Investor ROI"])
# --- TAB 1: SELLER NET SHEET ---
with tab1:
    st.subheader("Estimated Net to Seller")
    state = st.selectbox("Select State", ["Indiana", "Illinois", "Michigan", "Other"], key="seller_state")
    price = st.number_input("Listing Price ($)", value=350000, step=5000, key="seller_price")
    tax_rates = {"Indiana": 0.00, "Illinois": 0.001, "Michigan": 0.0015, "Other": 0.001}
    current_tax_rate = tax_rates[state]
    comm_pct = st.slider("Total Commission %", 1.0, 7.0, 6.0)
    mortgage_payoff = st.number_input("Mortgage Payoff ($)", value=200000)
    final_net = price - (price * (comm_pct / 100)) - (price * current_tax_rate) - mortgage_payoff
    st.metric("Estimated Net to Seller", f"${final_net:,.2f}")
    with st.expander("📉 Analyze a lower offer"):
        offer_price = st.number_input("Buyer's Offer Price ($)", value=price - 10000)
        actual_loss = (price - offer_price) * (1 - (comm_pct / 100))
        st.write(f"**Real impact:** After commission savings, seller loses **${actual_loss:,.0f}**.")

# --- TAB 2: BUYER PAYMENT ---
with tab2:
    st.subheader("Monthly Payment Estimator")
    home_price = st.number_input("Home Purchase Price ($)", value=350000)
    down_payment = st.number_input("Down Payment ($)", value=70000)
    interest_rate = st.slider("Interest Rate (%)", 3.0, 10.0, 6.5, step=0.1)
    loan_amount = home_price - down_payment
    m_rate = (interest_rate / 100) / 12
    m_pi = loan_amount * (m_rate * (1 + m_rate)**360) / ((1 + m_rate)**360 - 1)
    st.metric("Monthly P&I Payment", f"${m_pi:,.2f}")
    # --- TAB 3: INVESTOR ROI ---
with tab3:
    st.subheader("Fix & Flip Calculator")
    purchase = st.number_input("Buy Price ($)", value=200000)
    reno = st.number_input("Reno Budget ($)", value=50000)
    arv = st.number_input("After-Repair Value ($)", value=325000)
    profit = arv - (purchase + reno)
    st.metric("Potential Profit", f"${profit:,.0f}")

# 4. Global Paywall
st.divider()
if st.button("📑 Generate Branded PDF Report"):
    st.info("🔒 **PRO FEATURE:** Branded PDF reports require a Pro Subscription.")
    st.link_button("Upgrade to Pro ($9.99/mo)", "https://buy.stripe.com/your_link_here")
