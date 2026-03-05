import streamlit as st
import random

# Konfigurasi Halaman
st.set_page_config(page_title="Affiliate Content Engine Pro", layout="wide", page_icon="🎬")

# --- DATABASE LOGIC DENGAN TARGET AUDIENCE ---
def get_content(product_name, target_audience):
    # Kamus sederhana untuk Inggris
    translations = {"sepatu": "shoes", "tas": "bag", "botol": "water bottle", "lampu": "lamp", "hp": "smartphone"}
    words = product_name.lower().split()
    translated_name = " ".join([translations.get(w, w) for w in words])

    # 1. VISUAL PROMPTS (Disesuaikan dengan Target)
    visual_styles = {
        "Emak-Emak / Ibu Rumah Tangga": f"Clean bright kitchen background, practical usage of {translated_name}, soft daylight, realistic 4k.",
        "Anak Muda / Gen Z": f"Vibrant neon colors, trendy room setup, aesthetic transitions of {translated_name}, fast paced, 4k resolution.",
        "Profesional / Bapak-Bapak": f"Elegant dark office background, premium close up of {translated_name}, cinematic soft lighting, 8k detail."
    }
    
    selected_visual = visual_styles.get(target_audience)

    # 2. TELEPROMPTER SCRIPTS (Disesuaikan dengan Gaya Bicara)
    scripts = {
        "Emak-Emak / Ibu Rumah Tangga": {
            "Hook": f"Bun, capek nggak sih liat rumah berantakan? Untung ada {product_name} ini!",
            "Solution": f"Asli ini ngebantu banget, harganya juga gak bikin uang belanja kepotong banyak. Awet dan praktis!",
            "CTA": "Beli sekarang Bun, mumpung lagi diskon. Cek keranjang kuning atau link di bio ya!"
        },
        "Anak Muda / Gen Z": {
            "Hook": f"Gak mau fomo kan? Barang yang lagi viral ini akhirnya restok lagi, spill {product_name} check!",
            "Solution": f"Look-nya dapet banget, fungsional, dan pastinya bikin lo makin pede. No debat, ini must have item!",
            "CTA": "Link ada di bio, jangan ampe nangis gara-gara keabisan lagi!"
        },
        "Profesional / Bapak-Bapak": {
            "Hook": f"Investasi terbaik untuk kenyamanan kerja Anda. Simak {product_name} yang satu ini.",
            "Solution": f"Kualitas material premium dengan fungsi maksimal. Sangat mendukung produktivitas harian Anda.",
            "CTA": "Dapatkan penawaran eksklusif hari ini melalui tautan di profil kami."
        }
    }
    
    # Tambahan Faktor Lucu (Opsional/Random)
    if random.random() > 0.5:
        scripts[target_audience]["Hook"] = f"Tadi niatnya cuma scroll, eh malah ketemu {product_name}. Dompet: 'Tolong jangan lagi!'"

    return selected_visual, scripts[target_audience]

# --- UI STREAMLIT ---
st.title("🎬 Affiliate Content Engine Pro")
st.markdown("Automasi konten Affiliate: **Prompt Video AI** + **Naskah Voiceover** sesuai Target!")

# Baris Input
col_in1, col_in2 = st.columns([2, 1])
with col_in1:
    product_input = st.text_input("Nama Produk:", placeholder="Contoh: Lampu Tidur Proyeksi")
with col_in2:
    target_input = st.selectbox("Target Audience:", 
                                ["Emak-Emak / Ibu Rumah Tangga", "Anak Muda / Gen Z", "Profesional / Bapak-Bapak"])

if product_input:
    visual_prompt, script_data = get_content(product_input, target_input)
    
    st.divider()
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🖼️ AI Visual Prompt")
        st.caption(f"Gaya: {target_input}")
        st.code(visual_prompt, language="text")
        st.info("💡 Copy ke Kling AI / Luma AI untuk bikin videonya.")
                
    with col2:
        st.subheader("🎤 Teleprompter Voiceover")
        st.success("Gunakan teks ini untuk dubbing atau AI Voice.")
        
        full_text = f"{script_data['Hook']}\n\n{script_data['Solution']}\n\n{script_data['CTA']}"
        st.text_area("Script Lengkap:", full_text, height=200)
        
        with st.expander("Lihat Struktur Naskah"):
            st.write(f"🪝 **Hook:** {script_data['Hook']}")
            st.write(f"💡 **Solution:** {script_data['Solution']}")
            st.write(f"📣 **CTA:** {script_data['CTA']}")

# --- FOOTER ---
st.sidebar.markdown(f"""
### 📊 Strategi {target_input.split(' / ')[0]}
- **Platform:** TikTok/Reels
- **Tone:** {'Ramah & Informatif' if 'Ibu' in target_input else 'To the point' if 'Bapak' in target_input else 'Energetik'}
- **Music Recommendation:** {'Lagu Viral Remix' if 'Muda' in target_input else 'Lagu Akustik Santai'}
""")


