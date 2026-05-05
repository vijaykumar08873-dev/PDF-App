import streamlit as st
from PIL import Image
import io
import os
from datetime import datetime

# --- APP KE ANDAR FOLDER BANANA ---
# Agar 'saved_pdfs' naam ka folder nahi hai, toh automatically bana dega
SAVE_DIR = "saved_pdfs"
if not os.path.exists(SAVE_DIR):
    os.makedirs(SAVE_DIR)

# --- UI SETUP ---
st.set_page_config(page_title="Image to PDF Maker", page_icon="📸", layout="centered")
st.title("📸 Photos to Single PDF Maker")
st.write("Apne phone ya computer se photos upload karein aur PDF banayein. Saari PDFs niche **'History Folder'** mein save ho jayengi!")

# Multiple photos upload
uploaded_files = st.file_uploader("Upload Photos (Ek sath kitni bhi select karein)", type=['png', 'jpg', 'jpeg'], accept_multiple_files=True)

if uploaded_files:
    if st.button("✨ Merge into Single PDF", use_container_width=True):
        with st.spinner("Aapki PDF ban rahi hai... Kripya intezaar karein."):
            try:
                images =[]
                for file in uploaded_files:
                    img = Image.open(file)
                    # PDF banne ke liye image ka color format 'RGB' hona zaroori hai
                    if img.mode != 'RGB':
                        img = img.convert('RGB')
                    images.append(img)
                
                if images:
                    pdf_buffer = io.BytesIO()
                    images[0].save(
                        pdf_buffer, 
                        format="PDF", 
                        resolution=100.0, 
                        save_all=True, 
                        append_images=images[1:]
                    )
                    
                    # --- PDF KO FOLDER MEIN SAVE KARNA ---
                    # Har PDF ka naam uske Time aur Date ke hisaab se alag hoga
                    timestamp = datetime.now().strftime("%d-%m-%Y_%H-%M-%S")
                    file_name = f"Merged_PDF_{timestamp}.pdf"
                    file_path = os.path.join(SAVE_DIR, file_name)
                    
                    # File ko folder ke andar likh dena (Save karna)
                    with open(file_path, "wb") as f:
                        f.write(pdf_buffer.getvalue())
                    
                    st.success(f"🎉 Process Complete! Aapki PDF ban gayi aur Folder mein save ho gayi hai.")
                    
                    # Turant download karne ka button
                    st.download_button(
                        label="📥 Download New PDF Now",
                        data=pdf_buffer.getvalue(),
                        file_name=file_name,
                        mime="application/pdf",
                        use_container_width=True
                    )
            except Exception as e:
                st.error(f"Kuch error aayi: {e}")

# --- FOLDER / HISTORY HISTORY DEKHNE KA SECTION ---
st.markdown("---")
st.header("📂 Saved PDFs Folder (History)")
st.write("Yahan aapki pehle banayi hui saari PDFs save hain. Aap inhe kabhi bhi download kar sakte hain:")

# Folder ke andar ki saari files ki list nikalna (Nayi file sabse upar dikhegi)
saved_files = sorted(os.listdir(SAVE_DIR), reverse=True)

if len(saved_files) > 0:
    for file in saved_files:
        file_path = os.path.join(SAVE_DIR, file)
        
        # File ko read karke download button banana
        with open(file_path, "rb") as f:
            file_data = f.read()
        
        st.download_button(
            label=f"📄 Download: {file}",
            data=file_data,
            file_name=file,
            mime="application/pdf"
        )
else:
    st.info("Abhi tak aapne koi PDF save nahi ki hai. Upar photos upload karke pehli PDF banayein!")
