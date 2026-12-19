"""CarbonLens India - AI carbon footprint coach (SDG 13: Climate Action)."""
import pandas as pd
import plotly.express as px
import streamlit as st
from sklearn.linear_model import LinearRegression

from ai_coach import get_ai_advice
from carbon import (DIETS, INDIA_AVG_MONTHLY_KG, TRAVEL_MODES,
                    calculate_footprint, rule_based_tips)

st.set_page_config(page_title="CarbonLens India", page_icon="🌍", layout="wide")
st.title("🌍 CarbonLens India")
st.caption("Know your carbon footprint. Get AI-powered, India-specific tips to reduce it. (SDG 13: Climate Action)")

if "history" not in st.session_state:
    st.session_state.history = []

# ---------- Sidebar: user input ----------
st.sidebar.header("Your monthly usage")
electricity = st.sidebar.number_input("Electricity (kWh / units)", 0, 2000, 200, step=10)
lpg = st.sidebar.number_input("LPG cylinders", 0.0, 5.0, 1.0, step=0.5)
st.sidebar.subheader("Travel (km per month)")
labels = {"petrol_car": "Car (petrol)", "two_wheeler": "Bike / scooter", "auto_rickshaw": "Auto-rickshaw",
          "bus": "Bus", "metro_train": "Metro / train", "flight": "Flight"}
travel = {m: st.sidebar.number_input(labels[m], 0, 10000, 0, step=10) for m in TRAVEL_MODES}
diet = st.sidebar.selectbox("Diet", DIETS, index=1, format_func=lambda d: d.replace("diet_", "").title())
language = st.sidebar.selectbox("AI advice language", ["English", "Hindi", "Tamil", "Telugu", "Marathi", "Bengali"])

breakdown = calculate_footprint(electricity, lpg, travel, diet)
total = breakdown["Total"]

tab1, tab2, tab3 = st.tabs(["📊 My Footprint", "📈 Trend & Prediction", "🤖 AI Coach"])

# ---------- Tab 1: footprint ----------
with tab1:
    c1, c2, c3 = st.columns(3)
    c1.metric("This month", f"{total} kg CO₂e")
    c2.metric("Indian average", f"{INDIA_AVG_MONTHLY_KG} kg CO₂e")
    diff = total - INDIA_AVG_MONTHLY_KG
    c3.metric("Compared to average", f"{abs(diff):.0f} kg {'above' if diff > 0 else 'below'}",
              delta=f"{diff:.0f}", delta_color="inverse")
    parts = {k: v for k, v in breakdown.items() if k != "Total"}
    left, right = st.columns(2)
    left.plotly_chart(px.pie(names=list(parts), values=list(parts.values()), title="Where your CO₂ comes from",
                             hole=0.4), use_container_width=True)
    right.plotly_chart(px.bar(x=["You", "India average"], y=[total, INDIA_AVG_MONTHLY_KG],
                              title="You vs India average (kg CO₂e/month)"), use_container_width=True)
    trees = total * 12 / 21  # one tree absorbs roughly 21 kg CO2 per year
    st.info(f"🌳 You would need about **{trees:.0f} trees** to absorb a year of this footprint.")

    month = st.text_input("Month label to save (e.g. 2026-12)", "2026-12")
    if st.button("💾 Save this month"):
        st.session_state.history.append({"month": month, **parts, "Total": total})
        st.success("Saved! See the Trend tab.")

# ---------- Tab 2: trend + prediction ----------
with tab2:
    if st.button("Load sample 6-month data"):
        sample = [("2026-07", 210), ("2026-08", 205), ("2026-09", 198), ("2026-10", 190), ("2026-11", 185), ("2026-12", 178)]
        st.session_state.history = [{"month": m, "Total": t} for m, t in sample]
    hist = pd.DataFrame(st.session_state.history)
    if len(hist) < 3:
        st.warning("Save at least 3 months (or load sample data) to see the trend and prediction.")
    else:
        hist["idx"] = range(len(hist))
        model = LinearRegression().fit(hist[["idx"]], hist["Total"])
        next_val = float(model.predict(pd.DataFrame({"idx": [len(hist)]}))[0])
        fig = px.line(hist, x="month", y="Total", markers=True, title="Your monthly footprint")
        fig.add_scatter(x=["Next month (predicted)"], y=[next_val], mode="markers",
                        marker=dict(size=14, color="red"), name="Prediction")
        st.plotly_chart(fig, use_container_width=True)
        trend = "falling 📉 great work!" if model.coef_[0] < 0 else "rising 📈, check the AI Coach tab"
        st.success(f"Predicted next month: **{next_val:.0f} kg CO₂e**. Your trend is {trend}")
        st.download_button("Download history (CSV)", hist.drop(columns="idx").to_csv(index=False), "history.csv")

# ---------- Tab 3: AI coach ----------
with tab3:
    st.subheader("Personalised tips")
    for tip in rule_based_tips(electricity, travel, diet, breakdown):
        st.markdown(f"- {tip}")
    if st.button("✨ Ask AI Coach"):
        advice, err = None, None
        with st.spinner("Thinking..."):
            try:
                advice = get_ai_advice(breakdown, diet, {k: v for k, v in travel.items() if v}, language)
            except Exception as e:
                err = str(e)
        if err:
            st.error(f"AI Coach error: {err}")
        elif advice:
            st.markdown(advice)
        else:
            st.info("Set the GEMINI_API_KEY environment variable to enable the AI coach. "
                    "The rule-based tips above work without it.")
