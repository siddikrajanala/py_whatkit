import streamlit as st
import pywhatkit as kit
from datetime import datetime

st.title("📩 WhatsApp Message Sender")

# User inputs
phone_number = st.text_input("Enter Phone Number (with country code)", "+91")
message = st.text_area("Enter Message")

send_now = st.checkbox("Send Instantly")
hour = st.number_input("Hour (24 format)", min_value=0, max_value=23, value=12)
minute = st.number_input("Minute", min_value=0, max_value=59, value=0)

if st.button("Send Message"):
    try:
        if send_now:
            kit.sendwhatmsg_instantly(phone_number, message, wait_time=10)
            st.success("Message sent instantly!")
        else:
            kit.sendwhatmsg(phone_number, message, hour, minute)
            st.success(f"Message scheduled at {hour}:{minute}")
    except Exception as e:
        st.error(f"Error: {e}")