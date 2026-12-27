import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Zippto Night Owl | Analytics", page_icon="🦉", layout="wide")

# Aggregated project outputs only. No customer-level or order-level records are included.
CITY = pd.DataFrame({
    "City": ["Bengaluru", "Mumbai", "Gurugram", "Hyderabad"],
    "Net GMV (₹M)": [32.12, 29.16, 17.01, 16.81],
    "Night contribution / order (₹)": [-2.68, -10.43, -52.41, -53.96],
})
DAY_NIGHT = pd.DataFrame({
    "Period": ["Day", "Night (00:00–04:00 IST)"],
    "Delivered orders": [144383, 29343],
    "AOV (₹)": [575.30, 475.08],
    "On-time rate (%)": [66.58, 80.31],
    "Refund rate (%)": [1.66, 3.71],
    "Contribution / order after fixed cost (₹)": [97.17, -22.78],
})
EXPERIMENT = pd.DataFrame({
    "Group": ["Control", "Free Delivery"],
    "Assigned customers": [20902, 21098],
    "Night orders": [13589, 15754],
    "Orders / assigned customer": [0.650129, 0.746706],
    "Night buyer incidence (%)": [21.175, 21.528],
    "Night AOV (₹)": [474.54, 475.54],
    "Contribution / assigned customer before fixed cost (₹)": [40.30, 27.82],
})

st.title("🦉 Zippto Night Owl")
st.caption("Midnight-to-4 AM grocery delivery | Analysis dashboard | Launch-period results")
st.info("This dashboard uses aggregated project metrics only. It does not contain raw customer or order-level data.")

page = st.sidebar.radio("Explore", ["Executive Overview", "City Profitability", "Experiment Analysis"])

if page == "Executive Overview":
    total = 173726
    night_share = 29343 / total * 100
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Launch-period delivered orders", f"{total:,}")
    c2.metric("Night order share", f"{night_share:.2f}%")
    c3.metric("Night repeat-customer rate", "85.72%")
    c4.metric("Night fixed store cost", "₹20.98 lakh")

    st.subheader("Day vs Night performance")
    st.dataframe(DAY_NIGHT, use_container_width=True, hide_index=True)
    a, b = st.columns(2)
    with a:
        fig = px.bar(DAY_NIGHT, x="Period", y="Delivered orders", title="Delivered orders")
        st.plotly_chart(fig, use_container_width=True)
    with b:
        fig = px.bar(DAY_NIGHT, x="Period", y="Contribution / order after fixed cost (₹)",
                     title="Contribution per order after allocated fixed cost", color="Period")
        st.plotly_chart(fig, use_container_width=True)
    st.subheader("Key interpretation")
    st.markdown(
        "- Night delivery improves on-time performance (80.31% vs 66.58%).\n"
        "- Night AOV is lower (₹475.08 vs ₹575.30), while the refund rate is higher (3.71% vs 1.66%).\n"
        "- After allocated fixed store costs, Night contribution is negative at −₹22.78 per order.\n"
        "- Night repeat-customer rate is 85.72%; retention is promising, but unit economics need improvement."
    )

elif page == "City Profitability":
    st.subheader("City-level Night contribution and net GMV")
    st.dataframe(CITY, use_container_width=True, hide_index=True)
    a, b = st.columns(2)
    with a:
        fig = px.bar(CITY.sort_values("Night contribution / order (₹)"), x="City",
                     y="Night contribution / order (₹)", title="Night contribution per order by city (₹)")
        fig.add_hline(y=0, line_dash="dash")
        st.plotly_chart(fig, use_container_width=True)
    with b:
        fig = px.bar(CITY.sort_values("Net GMV (₹M)", ascending=False), x="City", y="Net GMV (₹M)",
                     title="Net GMV by city (₹ millions)")
        st.plotly_chart(fig, use_container_width=True)
    st.caption("Night contribution per order: Bengaluru −₹2.68; Mumbai −₹10.43; Gurugram −₹52.41; Hyderabad −₹53.96.")

else:
    st.subheader("Free Delivery experiment")
    c1, c2, c3 = st.columns(3)
    c1.metric("Orders / assigned customer lift", "+14.85%")
    c2.metric("Contribution / assigned customer difference", "−₹12.48")
    c3.metric("Night buyer-incidence test", "Not significant", help="p = 0.3773")
    st.dataframe(EXPERIMENT, use_container_width=True, hide_index=True)
    a, b = st.columns(2)
    with a:
        fig = px.bar(EXPERIMENT, x="Group", y="Orders / assigned customer",
                     title="Orders per assigned customer")
        st.plotly_chart(fig, use_container_width=True)
    with b:
        fig = px.bar(EXPERIMENT, x="Group", y="Contribution / assigned customer before fixed cost (₹)",
                     title="Contribution per assigned customer before fixed cost (₹)")
        st.plotly_chart(fig, use_container_width=True)
    st.markdown(
        "**Interpretation:** Free Delivery increased orders per assigned customer by 14.85%, but reduced "
        "contribution per assigned customer before fixed costs by ₹12.48. Night buyer incidence was not "
        "statistically different between groups (p = 0.3773). Contribution difference was statistically "
        "significant (p < 0.001). Do not interpret the order lift alone as proof of profitable growth."
    )

st.divider()
st.caption("Zippto Night Owl case study | Currency: INR | Night window: 00:00–04:00 IST | Metrics are aggregated analysis outputs.")
