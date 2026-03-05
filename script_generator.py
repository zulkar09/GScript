import streamlit as st
import random

# Konfigurasi Halaman
st.set_page_config(page_title="Affiliate Content Engine Pro", layout="wide", page_icon="🎬")

# --- ENGINE AI GRATIS (LOGIKA INTERNAL) ---

def translate_and_optimize(product_name):
    """Simulasi AI Translator sederhana untuk keyword produk"""
    dictionary = {
        "sepatu": "shoes", "tas": "bag", "botol": "water bottle", 
        "lampu": "lamp", "hp": "smartphone", "baju": "shirt",
        "meja": "table", "kursi": "chair", "skincare": "cosmetic bottle"
    }
    words = product_name.lower().split()
    return " ".join([dictionary.get(w, w) for w in words])

def generate_all_content(product, target):
    translated = translate_and_optimize(product)
    
    # 1. Visual Prompt Generator (Gaya Otomatis)
    visual_templates = {
        "Emak-Emak / Ibu Rumah Tangga": f"Close-up of {translated} in a clean bright Indonesian home kitchen, cinematic soft morning sunlight, 4k, high resolution, realistic textures.",
        "Anak Muda / Gen Z": f"Aesthetic flatlay of {translated} with neon RGB lighting, urban bedroom background, trendy transitions, VHS grain filter, 4k, highly detailed.",
        "Profesional / Bapak-Bapak": f"Minimalist executive desk setup with {translated}, dark moody lighting, premium leather and wood textures, 8k resolution, professional photography."
    }

    # 2. Teleprompter Generator (Hook, Solution, CTA + Humor)
    # Kita buat database kalimat yang akan diacak oleh AI Engine kita
    humor_list = [
        "Dompet saya bilang jangan, tapi hati saya bilang CO sekarang!",
        "Barang ini lebih setia daripada mantan kamu, suer deh.",
        "Awas, liat video ini bisa menyebabkan keracunan belanja!"
    ]
    
    scripts = {
        "Emak-Emak / Ibu Rumah Tangga": {
            "Hook": f"Bunda, rahasia rumah rapi tapi tetap hemat ya cuma pakai {product} ini!",
            "Solution": f"Gak perlu mahal, yang penting fungsinya juara. Bikin tetangga pada nanya belinya di mana.",
            "CTA": "Klik link di bio nomor 15 ya Bun sebelum promonya hangus!"
        },
        "Anak Muda / Gen Z": {
            "Hook": f"Sumpah ini racun banget! {random.choice(humor_list)}",
            "Solution": f"Look-nya dapet, fungsionalitasnya gila. Cocok banget buat lo yang mau tampil beda.",
            "CTA": "Link di bio, stok menipis, jangan ampe nangis!"
        },
        "Profesional / Bapak-Bapak": {
            "Hook": f"Efisiensi adalah kunci. Tingkatkan performa harian Anda dengan {product}.",
            "Solution": f"Material berkualitas tinggi dengan durabilitas yang sudah teruji untuk jangka panjang.",
            "CTA": "Informasi pemesanan silakan klik tautan pada profil kami."
        }
    }

    # 3. Music Recommendation Engine
    music_styles = {
        "Emak-Emak / Ibu Rumah Tangga": "🎶 Musik: Akustik Gitar Santai atau Bossa Nova",
        "Anak Muda / Gen Z": "🎶 Musik: Lo-Fi Hip Hop atau Phonk yang lagi Trending",
        "Profesional / Bapak-Bapak": "🎶 Musik: Piano Corporate atau Deep House Minimalist"
    }

    return visual_templates[target], scripts[target], music_styles[target]

# --- UI STREAMLIT ---
st.title("🎬 AI Affiliate Content Engine (Gratis)")
st.markdown("Generate semua kebutuhan konten promosi tanpa API Key!")

col_in1, col_in2 = st.columns([2, 1])
with col_in1:
    product_name = st.text_input("Nama Produk (Indo):", placeholder="Misal: Lampu Belajar Minimalis")
with col_in2:
    target_audience = st.selectbox("Siapa Target Penontonnya?", 
                                    ["Emak-Emak / Ibu Rumah Tangga", "Anak Muda / Gen Z", "Profesional / Bapak-Bapak"])

if product_name:
    visual, script, music = generate_all_content(product_name, target_audience)
    
    st.divider()
    
    # Baris Hasil
    c1, c2, c3 = st.columns(3)
    
    with c1:
        st.subheader("🖼️ Video Prompt")
        st.info("Masukkan ke Kling AI / Luma")
        st.code(visual, language="text")
        
    with c2:
        st.subheader("🎤 Teleprompter")
        st.success("Baca naskah ini")
        st.write(f"**Hook:** {script['Hook']}")
        st.write(f"**Solution:** {script['Solution']}")
        st.write(f"**CTA:** {script['CTA']}")
        
    with c3:
        st.subheader("🎵 Background Musik")
        st.warning("Cari di CapCut/TikTok")
        st.write(music)
        st.markdown("---")
        st.write("**Mood Video:**")
        st.caption("Bright & Warm" if "Ibu" in target_audience else "Cool & Moody")

# --- SIDEBAR TIPS ---
st.sidebar.header("🚀 Tips Cuan Affiliate")
st.sidebar.write("- Gunakan Voiceover asli (suara kamu) agar lebih dipercaya penonton.")
st.sidebar.write("- Video AI jangan terlalu panjang, cukup 5-10 detik saja.")
st.sidebar.write("- Balas komentar penonton agar video kamu makin viral!")
