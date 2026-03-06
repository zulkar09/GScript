import streamlit as st
import random

# Konfigurasi Halaman
st.set_page_config(page_title="Affiliate Content Engine", layout="wide", page_icon="🎬")

# --- DATABASE VARIASI (KAMU BISA TAMBAH SENDIRI DI SINI) ---

# Koleksi Humor (Tambah baris baru di dalam kurung siku untuk variasi)
humor_bank = [
    "Dompet saya bilang jangan, tapi hati saya bilang CO sekarang!",
    "Barang ini lebih setia daripada mantan kamu, suer deh.",
    "Awas, liat video ini bisa menyebabkan keracunan belanja!",
    "Self-reward gak harus nunggu gajian, yang penting barangnya lucu!",
    "Barang ini kalau gak dibeli sekarang, besok pasti muncul di mimpi.",
    "Beli satu buat diri sendiri, satu lagi buat alasan biar dapet promo gratis ongkir!",
    "Awalnya cuma liat-liat, sekarang sudah di keranjang semua.",
    "Ini bukan belanja, ini investasi kebahagiaan.",
    "Tenang, diskon itu tanda alam semesta menyuruh kita beli.",
    "Kalau bukan sekarang, nanti keburu sold out terus nyesel.",
    "Dompet tipis tidak apa, yang penting hati tebal checkout.",
    "Saya cuma korban algoritma dan diskon.",
    "Barang ini levelnya bukan kebutuhan… tapi keharusan.",
    "Cuma nambah satu barang kok… kata saya ke keranjang yang sudah penuh.",
    "Kalau barang ini bisa ngomong, dia pasti bilang: ‘bawa aku pulang’.",
    "Belanja online itu seperti olahraga… jari yang kerja keras.",
    "Kalau lagi diskon gini, gak beli malah rugi secara mental.",
    "Barang ini cocok banget buat kamu yang hobinya bahagia.",
    "Saya tidak impulsif, saya hanya cepat mengambil keputusan.",
    "Keranjang: penuh. Dompet: panik. Hati: bahagia.",
    "Kadang kita tidak butuh barang baru… tapi tetap beli juga.",
    "Ini bukan racun, ini rekomendasi penuh kasih.",
    "Kalau lagi murah gini, logika boleh libur dulu.",
    "Barang kecil, tapi efek bahagianya besar.",
    "Beli sekarang, mikirnya nanti."
]

# Koleksi Hook sesuai Target
hooks_library = {
    "Emak-Emak / Ibu Rumah Tangga": [
        "Bun, rahasia rumah rapi tapi tetap hemat ya cuma pakai {product} ini!",
        "Solusi buat Bunda yang pengen sat-set di rumah, wajib punya {product}!",
        "Gak perlu mahal buat bikin dapur estetik, kuncinya ada di barang satu ini Bun.",
        "Tetangga pasti pada nanya nih belinya di mana kalau liat Bunda punya ini.",
        "Bun, sejak pakai {product} ini kerjaan rumah jadi lebih cepat selesai.",
        "Ini dia barang yang bikin emak-emak bilang: 'kok dari dulu gak beli ya?'",
        "Buat Bunda yang gak suka ribet, {product} ini bakal jadi penyelamat.",
        "Rahasia dapur rapi ala emak-emak rajin ternyata cuma pakai {product}.",
        "Bun, kalau punya {product} ini kerjaan rumah bisa sat-set banget.",
        "Barang kecil tapi efeknya bikin kerjaan rumah jauh lebih gampang.",
        "Bunda wajib tau sih barang satu ini, simpel tapi kepake setiap hari.",
        "Sejak ada {product}, kerjaan rumah rasanya setengahnya hilang.",
        "Bun, ini barang yang bikin dapur kelihatan lebih rapi dalam hitungan detik.",
        "Emak-emak praktis pasti langsung suka sama {product} ini.",
        "Kalau Bunda suka rumah rapi tapi males ribet, coba deh {product} ini.",
        "Barang viral yang lagi dipakai banyak ibu rumah tangga sekarang.",
        "Bun, ini solusi murah tapi kepake tiap hari di rumah.",
        "Yang suka beres-beres pasti ngerti kenapa {product} ini penting banget.",
        "Awalnya iseng beli {product}, ternyata sekarang kepake terus tiap hari.",
        "Bun, ini salah satu barang dapur yang bikin hidup lebih praktis.",
        "Kalau lihat {product} ini, emak-emak pasti langsung kepikiran: 'ini berguna banget!'",
        "Bunda yang suka rumah rapi pasti gak bakal nyesel punya {product} ini.",
        "Barang simpel tapi bikin rumah terasa lebih teratur."
        "Ini barang lagi viral banget, tapi anehnya masih banyak yang belum tau {product}.",
        "Stok {product} ini sering banget habis, jadi kalau masih ada sekarang mending cek dulu.",
        "Banyak yang nyesel baru tau {product} ini setelah sold out.",
        "Kalau lihat barang kayak gini masih ada stoknya tuh jarang banget.",
        "Ini salah satu barang yang sering muncul di keranjang orang sekarang.",
        "Banyak yang checkout {product} ini, tapi gak banyak yang share.",
        "Kalau barang ini habis lagi, biasanya lama restocknya.",
        "Produk kecil tapi lagi sering banget dicari orang.",
        "Kalau suka barang praktis, biasanya orang langsung ambil {product} ini.",
        "Ini salah satu barang yang diam-diam lagi banyak dibeli orang."
    ],
    "Anak Muda / Gen Z": [
        "Sumpah ini racun banget! Gak kuat liat {product} se-aesthetic ini.",
        "POV: Lo nemu barang yang bikin hidup lo 10x lebih mudah tapi tetep keren.",
        "Gak fomo gak asik, barang viral {product} akhirnya restok lagi!",
        "Definisi kecil-kecil cabe rawit, mungil tapi fungsinya gila banget.",
        "Ini sih bukan cuma barang, ini upgrade lifestyle.",
        "Gue kira ini gimmick doang, ternyata kepake banget.",
        "Warning: liat {product} ini bisa bikin langsung pengen checkout.",
        "Barang kecil tapi efek 'kok gue baru tau sekarang?'",
        "Lo yang suka barang aesthetic pasti langsung jatuh cinta sama ini.",
        "Random nemu {product} ini, sekarang malah jadi favorit.",
        "Kalau lo suka yang praktis tapi tetap keren, ini sih wajib punya.",
        "Ini definisi belanja yang gak bakal lo sesali.",
        "Barang viral yang ternyata beneran worth it.",
        "Satu kata buat {product} ini: genius.",
        "Ini sih levelnya bukan lucu lagi, tapi berguna banget.",
        "Buat lo yang hidupnya serba sat-set, {product} ini cocok banget.",
        "Kadang solusi hidup sesimpel barang kecil kayak gini.",
        "Jujur gue beli ini cuma karena lucu… ternyata kepake tiap hari.",
        "Minimalis, aesthetic, tapi fungsinya gak main-main.",
        "Kalau barang viralnya kayak gini sih, gue paham kenapa laku keras.",
        "Ini tipe barang yang bikin temen lo nanya: 'beli di mana?'",
        "Serius deh, ini salah satu random buy terbaik gue.",
        "Barang simpel tapi bikin hidup terasa lebih praktis.",
        "Sekali punya {product} ini, susah balik ke cara lama."
        "Kalau kamu sering ribet gara-gara ini, coba lihat {product} ini dulu.",
        "Masalah kecil ini ternyata bisa selesai cuma pakai {product}.",
        "Banyak orang ngalamin ini tiap hari, tapi solusinya ternyata simpel banget.",
        "Kalau kamu sering kesel gara-gara hal ini, {product} ini bisa bantu banget.",
        "Hal kecil ini sering bikin repot, sampai akhirnya nemu {product}.",
        "Gue juga dulu ngalamin masalah ini sampai nemu barang ini.",
        "Ternyata solusi dari masalah ini cuma butuh satu barang kecil.",
        "Kalau rumah / meja kamu sering berantakan, coba lihat ini dulu.",
        "Masalah sepele tapi sering kejadian, sampai akhirnya ketemu {product}.",
        "Ini barang yang bikin masalah kecil sehari-hari jadi lebih gampang.",
        "Awalnya gue kira {product} ini biasa aja… ternyata enggak.",
        "Gue baru sadar kenapa banyak orang beli {product} ini.",
        "Ada alasan kenapa barang kecil ini banyak direkomendasikan.",
        "Awalnya gue juga gak ngerti gunanya apa, sampai akhirnya coba sendiri.",
        "Barang kecil ini ternyata punya fungsi yang gak kepikiran sebelumnya.",
        "Gue kira ini cuma lucu doang, ternyata kepake banget.",
        "Pas pertama lihat {product} ini gue bingung… sekarang malah sering dipakai.",
        "Ada satu detail dari {product} ini yang bikin beda.",
        "Ini tipe barang yang baru kerasa gunanya setelah dipakai.",
        "Gue baru ngerti kenapa barang ini sering direview orang."
    ],
    "Profesional / Bapak-Bapak": [
        "Efisiensi adalah kunci. Tingkatkan performa harian Anda dengan {product}.",
        "Investasi kecil untuk kenyamanan kerja jangka panjang.",
        "Kualitas material premium yang bicara. Profesional wajib punya ini.",
        "Upgrade setup meja kerja Anda agar makin produktif setiap hari.",
        "Efisiensi adalah kunci. Tingkatkan performa harian Anda dengan {product}.",
        "Investasi kecil untuk kenyamanan kerja jangka panjang.",
        "Kualitas material premium yang bicara. Profesional wajib punya ini.",
        "Upgrade setup meja kerja Anda agar makin produktif setiap hari.",
        "Kerja lebih rapi dan fokus dimulai dari detail kecil seperti {product}.",
        "Peralatan kerja yang tepat bisa membuat hari Anda jauh lebih efisien.",
        "Barang simpel tapi sangat membantu rutinitas kerja harian.",
        "Solusi praktis untuk Anda yang menghargai efisiensi waktu.",
        "Setup kerja yang baik selalu dimulai dari alat yang tepat.",
        "Profesional biasanya memperhatikan detail kecil seperti ini.",
        "Jika kenyamanan kerja penting bagi Anda, {product} ini patut dipertimbangkan.",
        "Satu tambahan kecil di meja kerja yang memberi dampak besar.",
        "Desain simpel, fungsi maksimal untuk aktivitas kerja harian.",
        "Bekerja lebih nyaman dimulai dari peralatan yang tepat.",
        "Bagi yang bekerja serius, detail kecil seperti ini sangat berarti.",
        "Produktivitas sering meningkat dari alat sederhana seperti {product}.",
        "Solusi elegan untuk membuat meja kerja lebih tertata.",
        "Performa kerja sering dipengaruhi oleh kenyamanan setup Anda.",
        "Barang kecil, tapi manfaatnya terasa setiap hari.",
        "Untuk Anda yang menghargai kualitas dan fungsi sekaligus.",
        "Pilihan tepat bagi profesional yang ingin bekerja lebih praktis.",
        "Detail kecil yang membuat rutinitas kerja terasa lebih ringan.",
        "Jika Anda suka setup kerja yang rapi, ini layak dicoba.",
        "Bekerja dengan alat yang tepat membuat semuanya lebih efisien."
    ]
}

# ultra camera
camera_movements = [
    "slow cinematic pan from left to right",
    "slow cinematic pan from right to left",
    "smooth forward push-in camera movement",
    "slow zoom-in revealing product details",
    "smooth zoom-out revealing full product",
    "top-down camera slowly descending",
    "low angle camera slowly rising up",
    "orbit camera rotating around the product",
    "360 degree smooth product rotation shot",
    "diagonal cinematic sweep movement",

    "handheld vlog style movement for natural feel",
    "steady gimbal tracking shot following product",
    "slow slider movement across the product",
    "macro push-in focusing on tiny details",
    "focus pull transition between product parts",

    "dynamic quick zoom transition",
    "arc shot circling around the product",
    "over-the-shoulder reveal shot",
    "dramatic cinematic reveal from behind object",
    "product slide-in reveal from frame edge",

    "top-down flat lay camera sweep",
    "slow tilt up revealing the product",
    "slow tilt down highlighting product surface",
    "smooth parallax camera movement",

    "close-up tracking along product edges",
    "side-to-side slider motion",
    "macro glide across product texture",
    "product emerging into frame with push motion",
    "cinematic reveal through foreground objects",
    "slow floating camera movement around product"
]

lighting_styles = [
    "soft studio lighting with balanced shadows",
    "bright commercial lighting with clean highlights",
    "dramatic spotlight lighting on dark background",
    "natural window daylight with soft shadows",
    "golden hour warm sunlight glow",

    "cool modern LED lighting setup",
    "neon cyberpunk lighting with vibrant colors",
    "high contrast lighting for premium look",
    "soft diffused lighting for smooth texture",
    "backlight silhouette highlighting product shape",

    "rim lighting outlining product edges",
    "luxury glossy lighting reflections",
    "clean ecommerce lighting setup",
    "studio softbox lighting with even exposure",
    "bright minimalist lighting style",

    "warm cozy indoor lighting atmosphere",
    "daylight balanced lighting with natural tone",
    "high key lighting with bright white background",
    "low key dramatic lighting with deep shadows",

    "subtle ambient lighting for lifestyle mood",
    "modern tech product lighting style",
    "cinematic film lighting style",
    "professional product photography lighting",

    "reflected light on glossy surface",
    "spotlight fade-in lighting reveal",
    "soft halo lighting around product",
    "gradient background lighting effect",
    "neutral shadowless product lighting",
    "luxury boutique style lighting",
    "subtle vignette lighting focus"
]

scene_backgrounds = [
    "modern minimalist desk setup",
    "clean white studio background",
    "cozy home living room environment",
    "aesthetic kitchen countertop scene",
    "organized workspace desk background",

    "bright window side table setup",
    "minimalist shelf display background",
    "luxury marble table surface",
    "wooden table rustic aesthetic",
    "modern apartment interior scene",

    "bedroom nightstand setup",
    "coffee shop table aesthetic",
    "tech workspace gaming desk",
    "clean bathroom countertop setup",
    "outdoor garden table scene",

    "balcony morning sunlight setup",
    "urban apartment window view background",
    "studio product photography backdrop",
    "neutral pastel background aesthetic",
    "marble kitchen island surface",

    "modern office desk environment",
    "minimalist Scandinavian interior",
    "natural wood desk environment",
    "soft fabric surface background",
    "luxury dark stone table",

    "aesthetic flat lay surface",
    "clean tech review desk setup",
    "home organization shelf scene",
    "simple neutral gradient background",
    "soft carpet floor background"
]

# Koleksi Visual Prompt (AI Video)
visual_styles = [
    "cinematic slow motion, soft studio lighting, high resolution 4k",
    "dynamic fast cuts, urban aesthetic, neon lighting, trendy vibe",
    "minimalist clean background, rotating 360 view, sharp focus",
    "lifestyle outdoor shot, golden hour sunlight, realistic texture",
    "macro close-up, showing every detail, professional product photography",
    "top-down flat lay composition, aesthetic arrangement, soft shadows",
    "bright ecommerce studio lighting, pure white background, crisp detail",
    "handheld natural vlog style, casual lifestyle feel, realistic movement",
    "dramatic spotlight lighting, dark background, luxury product mood",
    "clean tech review style, modern desk setup, sharp lighting",

    "cozy home environment, warm ambient lighting, relaxed atmosphere",
    "before and after transition shot, satisfying transformation style",
    "smooth product spin animation, glossy reflection surface",
    "overhead desk setup aesthetic, organized workspace vibe",
    "high contrast studio lighting, premium commercial look",

    "slow panning camera movement, cinematic product reveal",
    "depth of field focus, blurred background bokeh effect",
    "natural daylight by window, soft realistic shadows",
    "modern minimalist product showcase, neutral color palette",
    "trendy social media style, quick zoom transitions",
    "clean infographic style product demo, simple visual explanation",
    prompt = f"{product}, {camera}, {lighting}, {background}"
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
st.title("🎬 Affiliate Engine")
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

