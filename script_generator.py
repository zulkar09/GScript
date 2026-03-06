import streamlit as st
import random

# Konfigurasi Halaman
st.set_page_config(page_title="Affiliate Content Engine Pro", layout="wide", page_icon="🎬")

# --- DATABASE VARIASI (KAMU BISA TAMBAH SENDIRI DI SINI) ---

# Koleksi Humor (Tambah baris baru di dalam kurung siku untuk variasi)
humor_bank = [
    "Dompet saya bilang jangan, tapi hati saya bilang CO sekarang!",
    "Barang ini lebih setia daripada mantan kamu, suer deh.",
    "Awas, liat video ini bisa menyebabkan keracunan belanja!",
    "Self-reward gak harus nunggu gajian, yang penting barangnya lucu!",
    "Barang ini kalau gak dibeli sekarang, besok pasti muncul di mimpi.",
    "Beli satu buat diri sendiri, satu lagi buat alasan biar dapet promo gratis ongkir!"
]

# Koleksi Hook sesuai Target
hooks_library = {
    "Emak-Emak / Ibu Rumah Tangga": [
        "Bun, rahasia rumah rapi tapi tetap hemat ya cuma pakai {product} ini!",
        "Solusi buat Bunda yang pengen sat-set di rumah, wajib punya {product}!",
        "Gak perlu mahal buat bikin dapur estetik, kuncinya ada di barang satu ini Bun.",
        "Tetangga pasti pada nanya nih belinya di mana kalau liat Bunda punya ini."
    ],
    "Anak Muda / Gen Z": [
        "Sumpah ini racun banget! Gak kuat liat {product} se-aesthetic ini.",
        "POV: Lo nemu barang yang bikin hidup lo 10x lebih mudah tapi tetep keren.",
        "Gak fomo gak asik, barang viral {product} akhirnya restok lagi!",
        "Definisi kecil-kecil cabe rawit, mungil tapi fungsinya gila banget."
    ],
    "Profesional / Bapak-Bapak": [
        "Efisiensi adalah kunci. Tingkatkan performa harian Anda dengan {product}.",
        "Investasi kecil untuk kenyamanan kerja jangka panjang.",
        "Kualitas material premium yang bicara. Profesional wajib punya ini.",
        "Upgrade setup meja kerja Anda agar makin produktif setiap hari."
    ]
}

# Koleksi Visual Prompt (AI Video)
visual_styles = [
    "cinematic slow motion, soft studio lighting, high resolution 4k",
    "dynamic fast cuts, urban aesthetic, neon lighting, trendy vibe",
    "minimalist clean background, rotating 360 view, sharp focus",
    "lifestyle outdoor shot, golden hour sunlight, realistic texture",
    "macro close-up, showing every detail, professional product photography"
]

# Koleksi Musik
music_library = [
    "🎶 Lofi Hip Hop - Chill & Relax",
    "🎶 Upbeat Pop - High Energy & Viral",
    "🎶 Acoustic Guitar - Warm & Family Vibes",
    "🎶 Deep House - Modern & Professional",
    "🎶 Cinematic Piano - Elegant & Luxury",
    "🎶 Indonesian Dangdut Remix - FYP Material"
]

# --- LOGIKA GENERATOR ---

def generate_full_content(product, target):
    # Pilih secara acak
    selected_visual = random.choice(visual_styles)
    selected_hook = random.choice(hooks_library[target])
    selected_humor = random.choice(humor_bank)
    selected_music = random.choice(music_library)
    
    # Gabungkan Visual Prompt
    final_visual = f"{selected_visual} featuring {product}, highly detailed, 8k."
    
    # Gabungkan Teleprompter
    teleprompter = {
        "Hook": selected_hook.format(product=product),
        "Humor": selected_humor,
        "Solution": f"Fungsinya bener-bener membantu banget buat sehari-hari. Desain {product} ini juga beneran dipikirin banget.",
        "CTA": "Cek link di bio nomor urut 77 atau keranjang kuning sekarang!"
    }
    
    return final_visual, teleprompter, selected_music

# --- TAMPILAN APLIKASI ---
st.title("🎬 Ultra Affiliate Engine (Randomized)")
st.markdown("Klik tombol generate berulang kali untuk mendapatkan ide yang berbeda-beda!")

col_in1, col_in2 = st.columns([2, 1])
with col_in1:
    product_name = st.text_input("Nama Produk:", placeholder="Misal: Botol Minum 2 Liter")
with col_in2:
    target_audience = st.selectbox("Target Penonton:", list(hooks_library.keys()))

if st.button("🚀 Generate Variasi Konten", type="primary"):
    if product_name:
        v_prompt, t_script, v_music = generate_full_content(product_name, target_audience)
        
        st.divider()
        c1, c2 = st.columns(2)
        
        with c1:
            st.subheader("🖼️ Visual Prompt (Untuk AI Video)")
            st.code(v_prompt, language="text")
            st.caption("Salin ke Kling/Luma AI. Tekan generate lagi untuk gaya visual berbeda.")
            
            st.subheader("🎶 Musik Rekomendasi")
            st.warning(v_music)
            
        with c2:
            st.subheader("🎤 Teleprompter (Voiceover)")
            # Gabungkan naskah agar enak dibaca
            naskah_lengkap = f"{t_script['Hook']}\n\n{t_script['Humor']}\n\n{t_script['Solution']}\n\n{t_script['CTA']}"
            st.text_area("Naskah:", naskah_lengkap, height=250)
            st.success("Baca naskah di atas dengan nada ceria!")
    else:
        st.warning("Masukkan nama produk dulu ya!")

# --- FOOTER ---
st.sidebar.markdown("""
### 💡 Cara Menambah Variasi
Untuk menambah variasi, kamu tinggal buka kode `app.py` dan tambahkan kalimat baru di dalam:
1. `humor_bank`
2. `hooks_library`
3. `visual_styles`
4. `music_library`

Pastikan setiap kalimat baru diapit tanda kutip dan dipisah koma.
""")
