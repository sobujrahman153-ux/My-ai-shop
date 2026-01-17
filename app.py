import streamlit as st

st.title("👶 আমার ছোট্ট খেলনার দোকান")

# তোমার ১০টি খেলনা
st.subheader("🎁 আমাদের সেরা খেলনা")
items = ["টেডি বিয়ার", "রিমোট গাড়ি", "রঙিন বল", "ছোট্ট বই", "পুতুল", "চকলেট", "জুতো", "টুপি", "ঘড়ি", "ব্যাগ"]

for toy in items:
    with st.container(border=True):
        st.write(f"🧸 খেলনার নাম: **{toy}**")
        st.write("⭐ রিভিউ: এই খেলনাটা অনেক সুন্দর!")
        st.button(f"কিনতে চাই - {toy}")

# তোমার ট্রাকের নিয়ম
st.markdown("---")
st.subheader("🚚 ট্রাক মামার নিয়ম (Transport)")
st.success("১. তোমার বাড়ি গিয়ে খেলনা দিয়ে আসবে।\n২. পাপা টাকা দেবে তখন খেলনা রাখবে।")
