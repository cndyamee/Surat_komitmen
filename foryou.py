import streamlit as st

# Konfigurasi Halaman
st.set_page_config(page_title="Surat Kesepakatan Hubungan", page_icon="📜", layout="centered")

# Custom CSS untuk tampilan kartu dan tombol yang estetik
st.markdown("""
    <style>
    .main {
        background-color: #fff9f9;
    }
    .stButton>button {
        width: 100%;
        border-radius: 25px;
        background-color: #d63031;
        color: white;
        font-weight: bold;
        border: none;
        height: 50px;
    }
    .agreement-card {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        border-left: 6px solid #d63031;
        box-shadow: 0 4px 10px rgba(0,0,0,0.05);
        margin-bottom: 20px;
        color: #2d3436;
    }
    .header-text {
        text-align: center;
        color: #d63031;
        font-family: 'Georgia', serif;
    }
    .noted-tag {
        background-color: #ffeaa7;
        padding: 2px 8px;
        border-radius: 4px;
        font-weight: bold;
        color: #d63031;
    }
    </style>
    """, unsafe_allow_html=True)

# Inisialisasi Session State Login
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

# --- HALAMAN LOGIN ---
if not st.session_state.logged_in:
    st.markdown("<h2 class='header-text'>🔐 AKSES TERBATAS</h2>", unsafe_allow_html=True)
    st.write("Silakan masukkan kode akses untuk membaca isi pesan ini.")
    st.info("💡 Petunjuk: Tanggal, Bulan, dan Tahun lahir aku (Format: DDMMYY)")
    
    password = st.text_input("Kode Akses:", type="password", placeholder="Masukan 6 angka...")
    
    if st.button("BUKA PESAN"):
        if password == "110206":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Kode salah! Coba ingat-ingat lagi ya Nona Cantik lahir tanggal berapa..")

# --- HALAMAN UTAMA (ISI SURAT SESUAI REQUEST) ---
else:
    st.markdown("<h1 class='header-text'>📜 SURAT KESEPAKATAN HUBUNGAN</h1>", unsafe_allow_html=True)
    st.write("---")
    st.write("**Kepada Yth: M. Dani Akbar (ditempat)**")
    
    st.write("""
    Saya yang bertanda tangan di bawah ini, menyatakan bahwa surat ini dibuat atas dasar rasa sayang dan saling menghargai, 
    agar kita berdua merasa aman, nyaman, dan bisa bertumbuh bersama dalam hubungan ini.
    """)
    
    st.write("Adapun isi kesepakatan dalam hubungan ini adalah sebagai berikut:")

    # POIN 1: BATASAN FISIK
    st.markdown("""
    <div class="agreement-card">
        <h3>1. Batasan Fisik <span class="noted-tag">(NOTED!)</span></h3>
        <ul>
            <li>Setiap bentuk kontak fisik harus didasari oleh rasa nyaman kedua belah pihak. Jika salah satu merasa tidak nyaman, maka pihak lain wajib menghargai tanpa merasa tersinggung, saya bersepakat untuk saling menjaga batasan fisik tertentu. Dan untuk pihak yang bersangkutan diharapkan setuju dan berkomitmen penuh.</li>
            <li><b>Hak untuk Berkata Tidak:</b> Kita memiliki hak penuh atas tubuh masing-masing. Kata 'tidak' atau 'berhenti' harus langsung dihormati tanpa perlu ada perdebatan.</li>
            <li><b>Penghormatan terhadap Area Sensitif:</b> Dengan ini, pihak yang bersangkutan diharapkan setuju dan berkomitmen penuh untuk menghormati otonomi tubuh saya dengan tidak melakukan sentuhan fisik pada area-area pribadi (seperti dada, area sensitif, atau bagian tubuh lain yang melanggar norma).</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    check1 = st.checkbox("Saya menyetujui Poin 1 (Batasan Fisik)")

    # POIN 2: BATASAN LAWAN JENIS
    st.markdown("""
    <div class="agreement-card">
        <h3>2. Batasan Interaksi dengan Lawan Jenis</h3>
        <ul>
            <li>Tidak boleh ada panggilan khusus untuk teman lawan jenis, kecuali jika itu memang panggilan julukannya.</li>
            <li>Boleh chat dengan lawan jenis, tetapi harus berdasarkan maksud dan tujuan tertentu.</li>
            <li>Menyetujui untuk tidak memberikan panggilan sayang, perhatian yang berlebihan ataupun hanya sekedar <b>EMPATI</b>.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    check2 = st.checkbox("Saya menyetujui Poin 2 (Interaksi Lawan Jenis)")

    # POIN 3: KOMUNIKASI
    st.markdown("""
    <div class="agreement-card">
        <h3>3. Batasan Komunikasi & Resolusi Konflik</h3>
        <ul>
            <li><b>Komitmen Penyelesaian:</b> Pihak yang bersangkutan menyatakan setuju untuk tidak melakukan <i>silent treatment</i> jika ada masalah, <b>kecuali dari pihak WANITA</b>.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    check3 = st.checkbox("Saya menyetujui Poin 3 (Komunikasi)")

    # PENUTUP & KONSEKUENSI
    st.markdown("### **PENUTUP**")
    st.write("""
    Adapun surat ini saya buat dengan sebenar–benarnya dan dengan kepenuhan hati. Saya berharap pihak yang bersangkutan 
    **MENYETUJUI DAN MENGHARGAI** apa-apa yang telah saya buat ini.
    """)
    
    st.warning("""
    **Pernyataan Mutlak:** Apabila di kemudian hari ditemukan pelanggaran atau ketidakpatuhan terhadap poin-poin kesepakatan ini, 
    maka pihak yang bersangkutan menyatakan siap dan bersedia menerima segala keputusan serta konsekuensi sepihak 
    yang saya ambil tanpa adanya pembelaan atau keberatan!
    """)
    
    check_final = st.checkbox("SAYA (M. DANI AKBAR) MENYETUJUI SELURUH ISI SURAT DAN KONSEKUENSINYA.")

    st.divider()

    # TOMBOL AKHIR
    if check1 and check2 and check3 and check_final:
        if st.button("MENYATAKAN KOMITMEN PENUH"):
            st.balloons()
            st.success("Konfirmasi Diterima. Janji ini sekarang mengikat M. Dani Akbar.")
            st.write("Silakan screenshot layar ini sebagai bukti komitmen kamu.")
    else:
        st.write("*(Harap centang semua poin untuk memberikan persetujuan)*")

    st.caption("Sekian, Terimakasih.")