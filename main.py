import streamlit as st
from huggingface_hub import InferenceClient
from config import HF
import io

# ************* PAGE CONFIGURATION *************

st.set_page_config(
    page_title="IMORA AI",
    page_icon="💚",
    layout="wide"
)
st.image("Imoralogo.png", width=180)

st.markdown("""
<style>
.stApp {
    background-color: #164E4A;
}
</style>
""", unsafe_allow_html=True)

st.title("IMORA AI")
st.subheader("Imagine. Create. Inspire.")
# ************* PAGE CONFIGURATION *************

prompt=st.text_area("Enter your prompt here:", height=150)
generate_button=st.button("Generate Image")


def generate_image():
    if not prompt:
        return None

    with st.spinner("Generating image..."):
        client = InferenceClient(api_key=HF)
        image = client.text_to_image(
            prompt=prompt,
            model="black-forest-labs/FLUX.1-schnell"
        )

    return image
if generate_button:
    image = generate_image()
    if image:
        st.image(image, caption="Generated Image", use_container_width=True)
        img_bytes = io.BytesIO()
        image.save(img_bytes, format="PNG")
        img_bytes.seek(0)

        st.download_button(
            label="↧",
            data=img_bytes,
            file_name="generated_image.png",
            mime="image/png"
        )
    else:
        st.warning("Please enter a prompt first.")

    


