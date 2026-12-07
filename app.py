import smtplib
from email.mime.text import MIMEText
from datetime import datetime

import numpy as np
import plotly.graph_objects as go
import streamlit as st
from plotly.subplots import make_subplots

H, C, E = 6.626e-34, 3e8, 1.602e-19
TO_EMAIL_DEFAULT = "wjafdhal@gmail.com"
METALS = {"Cesium (Cs)": 2.1, "Natrium (Na)": 2.3, "Seng (Zn)": 4.3, "Tembaga (Cu)": 4.7}

st.set_page_config(page_title="Efek Fotolistrik & Dualisme Cahaya", page_icon="⚛️", layout="wide")

st.markdown("""
<style>
.stApp{background:radial-gradient(circle at 10% 0%,#1b1464 0%,#0b0f2e 45%,#050818 100%);color:#e8ecff}
h1,h2,h3{color:#fff}
.hero{padding:2rem;border-radius:24px;background:linear-gradient(135deg,#7f00ff,#00c6ff);
box-shadow:0 10px 40px rgba(0,198,255,.35);margin-bottom:1rem}
.hero h1{margin:0;font-size:2.2rem}
.card{padding:1rem 1.2rem;border-radius:16px;background:rgba(255,255,255,.07);
border:1px solid rgba(255,255,255,.15);margin-bottom:.8rem}
.tag{display:inline-block;padding:2px 10px;border-radius:99px;font-size:.75rem;font-weight:700}
.LOTS{background:#22c55e;color:#04210f}.MOTS{background:#facc15;color:#2b2200}.HOTS{background:#f43f5e;color:#fff}
div[data-testid="stMetric"]{background:rgba(255,255,255,.08);padding:12px;border-radius:14px}
button[data-baseweb="tab"]{font-weight:600}
</style>
""", unsafe_allow_html=True)

st.markdown("""<div class="hero"><h1>⚛️ Efek Fotolistrik & Dualisme Cahaya</h1>
<p style="margin:.3rem 0 0">Pembelajaran interaktif berbasis simulasi: Teori → Rumus → Simulasi → Contoh Soal → Latihan (LOTS • MOTS • HOTS)</p></div>""",
            unsafe_allow_html=True)

tabs = st.tabs(["🏠 Panduan", "📘 Teori", "🧮 Rumus", "🔬 Simulasi Fotolistrik",
                "🌊 Simulasi Dualisme", "✏️ Contoh Soal", "🎯 Latihan 10 Soal"])

# ---------------- PANDUAN ----------------
with tabs[0]:
    st.subheader("Alur Belajar Sistematis")
    cols = st.columns(5)
    steps = [("1️⃣ Teori", "Pahami konsep"), ("2️⃣ Rumus", "Kuasai persamaan"),
             ("3️⃣ Simulasi", "Eksplorasi variabel"), ("4️⃣ Contoh", "Lihat penyelesaian"),
             ("5️⃣ Latihan", "Uji pemahaman")]
    for c, (a, b) in zip(cols, steps):
        c.markdown(f'<div class="card"><b>{a}</b><br>{b}</div>', unsafe_allow_html=True)
    st.markdown("""**Tujuan pembelajaran**
- Menjelaskan gejala efek fotolistrik dan kegagalan teori gelombang klasik.
- Menghitung energi foton, energi kinetik maksimum, frekuensi/panjang gelombang ambang, dan potensial henti.
- Menjelaskan dualisme gelombang-partikel cahaya dan gelombang de Broglie.""")

# ---------------- TEORI ----------------
with tabs[1]:
    st.subheader("📘 Teori Efek Fotolistrik")
    st.markdown("""
Efek fotolistrik adalah peristiwa **terlepasnya elektron dari permukaan logam** ketika disinari cahaya
berfrekuensi cukup tinggi. Elektron yang terlepas disebut **fotoelektron**.

**Fakta eksperimen yang tidak dapat dijelaskan teori gelombang:**
1. Elektron hanya lepas jika frekuensi cahaya ≥ **frekuensi ambang** (f₀), seberapa pun besar intensitasnya.
2. Energi kinetik maksimum fotoelektron **tidak bergantung intensitas**, hanya pada frekuensi.
3. Intensitas hanya menentukan **jumlah** fotoelektron (kuat arus).
4. Elektron lepas **hampir seketika** (< 10⁻⁹ s), tanpa waktu penundaan.

**Penjelasan Einstein (1905):** cahaya terdiri dari paket energi diskret yang disebut **foton**. Satu foton
diserap oleh satu elektron. Jika energi foton ≥ fungsi kerja (W), elektron lepas dan sisa energinya menjadi energi kinetik.
""")
    st.subheader("🌊⚛️ Dualisme Gelombang-Partikel")
    st.markdown("""
- **Sifat gelombang:** interferensi, difraksi, polarisasi (percobaan celah ganda Young).
- **Sifat partikel:** efek fotolistrik, efek Compton (foton memiliki energi dan momentum).
- **Louis de Broglie (1924):** partikel bermateri juga punya sifat gelombang. Difraksi elektron membuktikannya (Davisson–Germer).
- Sifat yang tampak bergantung pada **jenis eksperimen**, keduanya saling melengkapi.""")

# ---------------- RUMUS ----------------
with tabs[2]:
    st.subheader("🧮 Rumus Penting")
    a, b = st.columns(2)
    with a:
        st.markdown("**Energi foton**"); st.latex(r"E = hf = \dfrac{hc}{\lambda}")
        st.markdown("**Fungsi kerja**"); st.latex(r"W = hf_0 = \dfrac{hc}{\lambda_0}")
        st.markdown("**Persamaan Einstein**"); st.latex(r"E_{k,maks} = hf - W")
    with b:
        st.markdown("**Potensial henti**"); st.latex(r"eV_0 = E_{k,maks}")
        st.markdown("**Panjang gelombang de Broglie**"); st.latex(r"\lambda = \dfrac{h}{p} = \dfrac{h}{mv}")
        st.markdown("**Elektron dipercepat beda potensial V**"); st.latex(r"\lambda \approx \dfrac{1{,}226}{\sqrt{V}}\ \text{nm}")
    st.info("Konstanta: h = 6,626×10⁻³⁴ J·s | c = 3×10⁸ m/s | 1 eV = 1,602×10⁻¹⁹ J | hc = 1240 eV·nm")

# ---------------- SIMULASI 1 ----------------
with tabs[3]:
    st.subheader("🔬 Simulasi Efek Fotolistrik")
    c1, c2 = st.columns([1, 2])
    with c1:
        metal = st.selectbox("Logam target", list(METALS))
        W = METALS[metal]
        lam = st.slider("Panjang gelombang λ (nm)", 100, 700, 350, 5)
        inten = st.slider("Intensitas cahaya (%)", 0, 100, 60, 5)
        volt = st.slider("Tegangan V (volt)", -6.0, 10.0, 2.0, 0.5)
    f = C / (lam * 1e-9)
    Eph = 1240 / lam
    f0 = W * E / H
    Ek = max(0.0, Eph - W)
    emits = Eph >= W
    Isat = inten * 0.1 if emits else 0
    cur = 0 if (not emits or volt < -Ek) else Isat * np.tanh((volt + Ek) / 3)
    with c1:
        st.markdown(f"### {'🟢 Elektron TERLEPAS' if emits else '🔴 Elektron TIDAK lepas'}")
    m = st.columns(5)
    m[0].metric("Frekuensi f", f"{f/1e14:.2f}×10¹⁴ Hz")
    m[1].metric("Energi foton", f"{Eph:.2f} eV")
    m[2].metric("Ek maks", f"{Ek:.2f} eV")
    m[3].metric("Potensial henti V₀", f"{Ek:.2f} V")
    m[4].metric("Kuat arus", f"{cur:.2f} µA")
    with c2:
        fig = make_subplots(rows=1, cols=2, subplot_titles=("Arus vs Tegangan (I–V)", "Ek maks vs Frekuensi"))
        v = np.linspace(-6, 10, 200)
        i = np.where((not emits) | (v < -Ek), 0, Isat * np.tanh((v + Ek) / 3))
        fig.add_trace(go.Scatter(x=v, y=i, line=dict(color="#00e5ff", width=4), name="I"), 1, 1)
        fig.add_trace(go.Scatter(x=[volt], y=[cur], mode="markers", marker=dict(size=14, color="#ff4081"), name="titik kini"), 1, 1)
        fr = np.linspace(0, 15e14, 100)
        fig.add_trace(go.Scatter(x=fr / 1e14, y=np.maximum(0, H * fr / E - W), line=dict(color="#b388ff", width=4), name="Ek(f)"), 1, 2)
        fig.add_trace(go.Scatter(x=[f / 1e14], y=[Ek], mode="markers", marker=dict(size=14, color="#ffea00"), name="kondisi kini"), 1, 2)
        fig.add_vline(x=f0 / 1e14, line_dash="dash", line_color="#ff9100", annotation_text="f₀", row=1, col=2)
        fig.update_xaxes(title_text="V (volt)", row=1, col=1)
        fig.update_yaxes(title_text="I (µA)", row=1, col=1)
        fig.update_xaxes(title_text="f (×10¹⁴ Hz)", row=1, col=2)
        fig.update_yaxes(title_text="Ek maks (eV)", row=1, col=2)
        fig.update_layout(template="plotly_dark", height=420, paper_bgcolor="rgba(0,0,0,0)",
                          plot_bgcolor="rgba(255,255,255,.04)", showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    st.markdown(f"""<div class="card"><b>Misi eksplorasi:</b> (1) Naikkan intensitas, apa yang berubah? (2) Ubah λ hingga elektron tepat lepas
(λ₀ = {1240/W:.0f} nm untuk {metal}). (3) Ganti logam, bagaimana f₀ berubah? (4) Gradien grafik Ek–f bernilai h.</div>""", unsafe_allow_html=True)

# ---------------- SIMULASI 2 ----------------
with tabs[4]:
    st.subheader("🌊 Simulasi Dualisme: Celah Ganda & Gelombang de Broglie")
    a, b = st.columns(2)
    with a:
        st.markdown("#### Interferensi celah ganda (sifat gelombang)")
        lam2 = st.slider("λ cahaya (nm)", 400, 700, 550, 10, key="l2")
        d = st.slider("Jarak antar celah d (µm)", 5, 50, 20, 1)
        w = st.slider("Lebar celah a (µm)", 1, 10, 3, 1)
        th = np.linspace(-0.12, 0.12, 1500)
        l_, d_, w_ = lam2 * 1e-9, d * 1e-6, w * 1e-6
        Iv = np.cos(np.pi * d_ * np.sin(th) / l_) ** 2 * np.sinc(w_ * np.sin(th) / l_) ** 2
        f2 = go.Figure(go.Scatter(x=th, y=Iv, fill="tozeroy", line=dict(color="#00e5ff")))
        f2.update_layout(template="plotly_dark", height=300, xaxis_title="sudut θ (rad)", yaxis_title="Intensitas relatif",
                         paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(f2, use_container_width=True)
        st.caption(f"Jarak antar pita terang (sudut kecil) ≈ λ/d = {l_/d_:.4f} rad. Foton datang satu per satu pun membentuk pola yang sama.")
    with b:
        st.markdown("#### Panjang gelombang de Broglie elektron")
        V = st.slider("Tegangan pemercepat (volt)", 10, 10000, 150, 10)
        lam_db = H / np.sqrt(2 * 9.109e-31 * E * V)
        st.metric("λ de Broglie", f"{lam_db*1e9:.4f} nm")
        Vs = np.linspace(10, 10000, 300)
        f3 = go.Figure(go.Scatter(x=Vs, y=H / np.sqrt(2 * 9.109e-31 * E * Vs) * 1e9, line=dict(color="#b388ff", width=4)))
        f3.add_trace(go.Scatter(x=[V], y=[lam_db * 1e9], mode="markers", marker=dict(size=14, color="#ffea00")))
        f3.update_layout(template="plotly_dark", height=300, xaxis_title="V (volt)", yaxis_title="λ (nm)",
                         showlegend=False, paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(f3, use_container_width=True)
        st.caption("Jarak antar atom kristal ≈ 0,1 nm, sehingga elektron ~150 V mengalami difraksi.")

# ---------------- CONTOH SOAL ----------------
with tabs[5]:
    st.subheader("✏️ Contoh Soal Berpembahasan")
    with st.expander("Contoh 1: Energi kinetik maksimum", expanded=True):
        st.markdown("Logam natrium (W = 2,3 eV) disinari cahaya λ = 400 nm. Hitung Ek maks dan potensial henti.")
        st.markdown("**Jawab:** E = 1240/400 = 3,1 eV  →  Ek = E − W = 3,1 − 2,3 = **0,8 eV**  →  V₀ = **0,8 V**")
    with st.expander("Contoh 2: Panjang gelombang ambang"):
        st.markdown("Fungsi kerja seng 4,3 eV. Tentukan λ₀ dan f₀.")
        st.markdown("**Jawab:** λ₀ = 1240/4,3 ≈ **288 nm**; f₀ = c/λ₀ = 3×10⁸ / 2,88×10⁻⁷ ≈ **1,04×10¹⁵ Hz**")
    with st.expander("Contoh 3: Gelombang de Broglie"):
        st.markdown("Elektron dipercepat dari diam oleh beda potensial 100 V. Hitung λ.")
        st.markdown("**Jawab:** λ ≈ 1,226/√100 = **0,1226 nm**")
    with st.expander("Contoh 4 (HOTS): Pengaruh intensitas"):
        st.markdown("Cahaya 300 nm (4,13 eV) menyinari tembaga (W = 4,7 eV). Intensitas dinaikkan 10 kali. Apakah ada arus?")
        st.markdown("**Jawab:** E = 4,13 eV < W = 4,7 eV → **tidak ada elektron lepas** meski intensitas naik, karena satu foton hanya berinteraksi dengan satu elektron.")

# ---------------- LATIHAN ----------------
Q = [
    ("LOTS", "Peristiwa terlepasnya elektron dari permukaan logam ketika disinari cahaya disebut ....",
     ["Efek Compton", "Efek fotolistrik", "Radiasi benda hitam", "Difraksi elektron"], 1),
    ("LOTS", "Elektron akan terlepas dari logam jika frekuensi cahaya yang digunakan ....",
     ["Lebih kecil dari frekuensi ambang", "Sama dengan nol", "Lebih besar atau sama dengan frekuensi ambang", "Berapa pun asal intensitas besar"], 2),
    ("LOTS", "Energi satu foton berfrekuensi f dinyatakan dengan ....",
     ["E = hf", "E = h/f", "E = f/h", "E = hf²"], 0),
    ("LOTS", "Pada simulasi, ketika intensitas dinaikkan (f > f₀), besaran yang bertambah adalah ....",
     ["Energi kinetik maksimum", "Frekuensi ambang", "Jumlah fotoelektron (kuat arus)", "Fungsi kerja"], 2),
    ("MOTS", "Logam berfungsi kerja 2,0 eV disinari foton berenergi 3,5 eV. Energi kinetik maksimum fotoelektron adalah ....",
     ["1,5 eV", "2,0 eV", "3,5 eV", "5,5 eV"], 0),
    ("MOTS", "Fungsi kerja suatu logam 2,48 eV. Panjang gelombang ambangnya (hc = 1240 eV·nm) adalah ....",
     ["400 nm", "500 nm", "600 nm", "700 nm"], 1),
    ("MOTS", "Pada grafik Ek maks terhadap frekuensi hasil simulasi, gradien (kemiringan) garis menyatakan ....",
     ["Fungsi kerja logam", "Frekuensi ambang", "Konstanta Planck", "Kecepatan cahaya"], 2),
    ("HOTS", "Logam A (W = 2,0 eV) dan B (W = 4,0 eV) disinari cahaya 400 nm (3,1 eV) dengan intensitas B dibuat 10 kali lebih besar. Kesimpulan yang benar ....",
     ["Hanya A melepaskan elektron; B tetap tidak, karena energi foton < W_B",
      "B melepaskan elektron karena intensitasnya lebih besar",
      "A dan B sama-sama melepaskan elektron dengan Ek sama",
      "Tidak ada yang melepaskan elektron"], 0),
    ("HOTS", "Percobaan fotolistrik pada logam W = 4,2 eV menghasilkan potensial henti 2,0 V. Jika data ini dipakai untuk menganalisis sumber cahaya, energi foton dan panjang gelombangnya adalah ....",
     ["2,2 eV; 564 nm", "4,2 eV; 295 nm", "6,2 eV; 200 nm", "8,2 eV; 151 nm"], 2),
    ("HOTS", "Elektron dipercepat 150 V memiliki λ de Broglie ≈ 0,1 nm, sebanding dengan jarak antar atom kristal. Simpulan yang tepat dari fakta tersebut dan hasil simulasi dualisme adalah ....",
     ["Elektron hanya berperilaku sebagai partikel",
      "Berkas elektron dapat didifraksi kristal, membuktikan materi memiliki sifat gelombang",
      "Cahaya tidak memiliki sifat gelombang",
      "Difraksi hanya terjadi pada cahaya tampak"], 1),
]

def send_email(name, kelas, score, detail):
    body = (f"HASIL LATIHAN EFEK FOTOLISTRIK & DUALISME CAHAYA\nWaktu : {datetime.now():%d-%m-%Y %H:%M}\n"
            f"Nama  : {name}\nKelas : {kelas}\nNilai : {score}/100\n\n{detail}")
    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = f"Nilai Fotolistrik - {name} - {score}"
    sender, pwd = st.secrets["EMAIL_SENDER"], st.secrets["EMAIL_PASSWORD"]
    to = st.secrets.get("EMAIL_TO", TO_EMAIL_DEFAULT)
    msg["From"], msg["To"] = sender, to
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=20) as s:
        s.login(sender, pwd)
        s.send_message(msg)

with tabs[6]:
    st.subheader("🎯 Latihan 10 Soal (LOTS • MOTS • HOTS)")
    st.caption("Gunakan simulasi untuk membantu menjawab. Nilai otomatis dikirim ke email guru.")
    with st.form("quiz"):
        n1, n2 = st.columns(2)
        name = n1.text_input("Nama lengkap")
        kelas = n2.text_input("Kelas / NIS")
        ans = []
        for k, (lv, q, opts, _) in enumerate(Q):
            st.markdown(f'<span class="tag {lv}">{lv}</span> **{k+1}. {q}**', unsafe_allow_html=True)
            ans.append(st.radio("Pilih jawaban", opts, index=None, key=f"q{k}", label_visibility="collapsed"))
            st.divider()
        go_ = st.form_submit_button("🚀 Kirim Jawaban", use_container_width=True)
    if go_:
        if not name.strip():
            st.error("Isi nama terlebih dahulu.")
        elif st.session_state.get("done"):
            st.warning("Jawaban sudah dikirim. Muat ulang halaman untuk mengulang.")
        else:
            res, lines = 0, []
            for k, (lv, q, opts, key) in enumerate(Q):
                ok = ans[k] == opts[key]
                res += ok
                lines.append(f"{k+1}. [{lv}] {'BENAR' if ok else 'SALAH'} | jawaban: {ans[k]} | kunci: {opts[key]}")
            score = res * 10
            st.session_state["done"] = True
            st.balloons()
            st.success(f"Nilai {name}: **{score}/100** (benar {res} dari 10)")
            detail = "\n".join(lines)
            try:
                send_email(name, kelas, score, detail)
                st.info("📧 Nilai berhasil dikirim ke email guru.")
            except Exception as e:
                st.warning("Email belum terkirim (cek konfigurasi secrets).")
                st.download_button("Unduh hasil", f"{name}\n{kelas}\nNilai {score}\n\n{detail}", "hasil.txt")
            with st.expander("Lihat pembahasan singkat"):
                st.code(detail)
