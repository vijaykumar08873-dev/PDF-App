import streamlit as st
from PIL import Image
import io

# --- UI SETUP ---
st.set_page_config(page_title="Image to PDF Maker", page_icon="📸", layout="centered")
st.title("📸 Photos to Single PDF Maker")
st.write("Apne phone ya computer se kitni bhi photos upload karein aur un sabko jodkar ek Single PDF banayein!")

# Multiple photos upload karne ka option
uploaded_files = st.file_uploader("Upload Photos (Ek sath kitni bhi select karein)", type=['png', 'jpg', 'jpeg'], accept_multiple_files=True)

if uploaded_files:
    # Button tabhi aayega jab photos upload hongi
    if st.button("✨ Merge into Single PDF", use_container_width=True):
        with st.spinner("Aapki PDF ban rahi hai... Kripya intezaar karein."):
            try:
                images =[]
                
                # Har photo ko ek-ek karke open karna aur PDF format ke liye ready karna
                for file in uploaded_files:
                    img = Image.open(file)
                    
                    # PDF banne ke liye image ka color format 'RGB' hona zaroori hai
                    if img.mode != 'RGB':
                        img = img.convert('RGB')
                        
                    images.append(img)
                
                if images:
                    pdf_buffer = io.BytesIO()
                    
                    # Pehli photo ko PDF ka base banayenge aur baaki saari photos usme append (jod) denge
                    images[0].save(
                        pdf_buffer, 
                        format="PDF", 
                        resolution=100.0, 
                        save_all=True, 
                        append_images=images[1:] # Baaki bachi hui photos
                    )
                    
                    st.success(f"🎉 Process Complete! {len(images)} photos ki ek Single PDF taiyaar hai.")
                    
                    # Download Button
                    st.download_button(
                        label="📥 Download Merged PDF",
                        data=pdf_buffer.getvalue(),
                        file_name="My_Merged_Photos.pdf",
                        mime="application/pdf",
                        use_container_width=True
                    )
            except Exception as e:
                st.error(f"Kuch error aayi: {e}")