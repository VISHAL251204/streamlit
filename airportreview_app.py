import streamlit as st

st.title("✈️ Airport Utilities Review App")

st.header("Welcome to Airport Feedback System")
st.write("Rate the facilities and services at the airport")
st.text("Fill the details below")

st.markdown("### 📝 Airport Feedback Form")
st.markdown("Your feedback helps improve airport services")

# Image (keep any airport image in same folder as airport.png)
st.image("airports.png", caption="Airport Facilities")

# User Inputs
name = st.text_input("Enter your Name")

airport = st.text_input("Enter Airport Name")

age = st.number_input("Enter your Age")

facility = st.selectbox(
    "Select Facility",
    ["Cleanliness", "Security", "Food Court", "Staff Behavior", "Waiting Area"]
)

rating = st.slider("Rate the Facility", 1, 10)

suggestion = st.text_area("Any Suggestions")

# Submit Button
if st.button("Submit Review"):
    st.write("### ✅ Review Submitted")
    st.write("👤 Name:", name)
    st.write("🏢 Airport:", airport)
    st.write("🎂 Age:", age)
    st.write("🛠️ Facility:", facility)
    st.write("⭐ Rating:", rating)
    st.write("💡 Suggestion:", suggestion)
    st.write("🙏 Thank you for your feedback!")