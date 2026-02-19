import streamlit as st

# App Header
st.title("🚀 Real Estate Pro-Calc")
st.subheader("Professional Seller's Net Sheet")

# Input Section
st.sidebar.header("Property Details")
sale_price = st.sidebar.number_input("Sale Price ($)", min_value=0, value=500000, step=1000)
mortgage_payoff = st.sidebar.number_input("Current Mortgage Payoff ($)", min_value=0, value=300000, step=1000)

st.sidebar.header("Closing Costs")
comm_pct = st.sidebar.slider("Total Commission (%)", 0.0, 7.0, 6.0)
transfer_tax = st.sidebar.number_input("Transfer Tax / Escrow Fees ($)", value=2500)
misc_fees = st.sidebar.number_input("Repairs/Misc Credits ($)", value=1000)

# Calculations
total_commission = sale_price * (comm_pct / 100)
total_costs = total_commission + transfer_tax + misc_fees + mortgage_payoff
net_proceeds = sale_price - total_costs

# Display Results
st.divider()
col1, col2 = st.columns(2)

with col1:
    st.metric("Total Commission", f"${total_commission:,.2f}")
    st.write(f"Brokerage Split ({comm_pct}%)")

with col2:
    if net_proceeds > 0:
        st.metric("Estimated Net to Seller", f"${net_proceeds:,.2f}", delta_color="normal")
    else:
        st.metric("Estimated Shortfall", f"${net_proceeds:,.2f}", delta_color="inverse")

# Break Down Table
st.write("### Expense Breakdown")
data = {
    "Expense": ["Mortgage Payoff", "Commissions", "Closing/Escrow Fees", "Misc/Repairs"],
    "Amount": [f"${mortgage_payoff:,.2f}", f"${total_commission:,.2f}", f"${transfer_tax:,.2f}", f"${misc_fees:,.2f}"]
}
st.table(data)

# Pro Feature Teaser
st.info("💡 **Pro Tip:** Upgrade to the Pro Version to export this as a branded PDF for your client!")

if st.button("Generate Branded PDF (PRO ONLY)"):
    st.warning("Please upgrade to Pro to unlock PDF exports with your logo and photo.")
