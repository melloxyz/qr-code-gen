import streamlit as st
from qr_generator import qrcode_generator
from utils import make_vcard, make_ical_event
from io import BytesIO

st.title("QR Crie e Leia")

mode = st.selectbox("Type", ["URL/TEXT", "vCard (contact)", "Event (iCal)"])

if mode == "URL/TEXT":
    data = st.text_area("Text or URL")
elif mode == "vCard (contact)":
    name = st.text_input("Name")
    phone = st.text_input("Phone")
    email = st.text_input("Email")
    data = make_vcard(name, phone, email)
else:
    summary = st.text_input("Event summary")
    start = st.datetime_input("Start")
    end = st.datetime_input("End")
    data = make_ical_event(summary, start, end)

fill = st.color_picker("Fill color", "#000000")
back = st.color_picker("Back color", "#FFFFFF")
logo = st.file_uploader("Logo (PNG)", type=["png", "jpg", "jpeg"])
if st.button("Generate"):
    logo_path = None
    if logo:
        # read into Pillow via BytesIO
        logo_bytes = logo.read()
        logo_path = BytesIO(logo_bytes)
    img = qrcode_generator(data, fill_color=fill, back_color=back, logo_path=logo_path)
    buf = BytesIO()
    img.save(buf, format="PNG")
    st.image(buf)
    st.download_button("Download PNG", data=buf.getvalue(), file_name="qr.png", mime="image/png")
