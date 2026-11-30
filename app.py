import streamlit as st
import pandas as pd

st.set_page_config(page_title="Naa Expense Tracker", page_icon="💰")

st.markdown("""
<style>
.stApp { background-color: #FFF5F7; }
h1 { color: #FF4B6E !important; text-align: center; }
div.stButton > button { background-color: #FF4B6E; color: white; border-radius: 20px; width: 100%; font-size: 18px; }
</style>
""", unsafe_allow_html=True)

st.title("💰 Naa Expense Tracker")
st.write("✨ Naa dabbulu ekkada pothunnayo chuddam!")

if "data" not in st.session_state:
    st.session_state.data = []

col1, col2 = st.columns(2)
with col1:
    amount = st.number_input("💵 Amount entha?", min_value=1)
    category = st.selectbox("📂 Category", ["🍔 Food", "🚌 Travel", "🛍️ Shopping", "🎓 College", "✨ Others"])
with col2:
    date = st.date_input("📅 Date")
    note = st.text_input("📝 Note - ex: biryani")

if st.button("➕ Add Expense"):
    st.session_state.data.append([str(date), category, amount, note])
    st.success("Added! 🎉")
    st.balloons()

if st.session_state.data:
    df = pd.DataFrame(st.session_state.data, columns=["Date", "Category", "Amount", "Note"])
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Spent", f"₹{df['Amount'].sum()}")
    c2.metric("Total Entries", len(df))
    c3.metric("Biggest Expense", f"₹{df['Amount'].max()}")
    st.subheader("📊 Category wise Graph")
    st.bar_chart(df.groupby("Category")["Amount"].sum())
    st.subheader("📋 Naa List")
    st.dataframe(df, use_container_width=True)
    st.divider()
st.subheader("📥 Download / Clear")
if st.session_state.data:
    df2 = pd.DataFrame(st.session_state.data)
    csv = df2.to_csv(index=False)
    st.download_button("Download as CSV", csv, "my_expenses.csv", "text/csv")
    if st.button("Clear All Data"):
        st.session_state.data = []
        st.rerun()
