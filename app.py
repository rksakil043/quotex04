 
import streamlit as st
import random

st.title("Quotex Signal App")
st.write("এটি একটি ডেমো সিগন্যাল জেনারেটর টুল (শুধুমাত্র শেখার উদ্দেশ্যে)।")

# মার্কেট সিলেক্টর
market = st.selectbox("মার্কেট নির্বাচন করুন:", ["EUR/USD", "GBP/USD", "Gold", "BTC/USDT"])

# টাইমফ্রেম সিলেক্টর
timeframe = st.selectbox("টাইমফ্রেম নির্বাচন করুন:", ["1M", "5M", "15M", "30M"])

# সিগন্যাল জেনারেট বাটন
if st.button("Generate Signal"):
    signal = random.choice(["Buy", "Sell"])
    accuracy = random.randint(85, 95)
    st.success(f"মার্কেট: {market} | সিগন্যাল: {signal} | Timeframe: {timeframe} | Accuracy: {accuracy}%")
