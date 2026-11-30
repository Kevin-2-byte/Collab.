import html
import streamlit as st
from pathlib import Path
from supabase import create_client
from streamlit_autorefresh import st_autorefresh
from datetime import datetime, timezone, date

st.set_page_config(
    page_title="Collab | Ekosistem Kolaborasi Kampus",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ---------- SUPABASE CONNECTION ----------
@st.cache_resource
def get_supabase_client():
    return create_client(
        st.secrets["SUPABASE_URL"],
        st.secrets["SUPABASE_KEY"]
    )

supabase = get_supabase_client()

# ---------- STATE ----------
if "page" not in st.session_state:
    st.session_state.page = "landing"
if "notice" not in st.session_state:
    st.session_state.notice = ""
if "dashboard_menu" not in st.session_state:
    st.session_state.dashboard_menu = "Beranda"    

# ---------- STYLES ----------
css_path = Path(__file__).parent / "assets" / "style.css"
st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

def go(page):
    st.session_state.page = page
    st.rerun()

def pill(text, cls=""):
    return f'<span class="pill {cls}">{text}</span>'

def header():
    c1, c2, c3 = st.columns([1.2, 5, 1.3], vertical_alignment="center")
    with c1:
        st.markdown('<div class="brand">Collab<span>.</span></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(
            '<div class="navlinks">'
            '<a href="#tentang">Tentang Kami</a>'
            '<a href="#ekosistem">Ekosistem Kampus</a>'
            '<a href="#panduan">Panduan Kolaborasi</a>'
            '</div>', unsafe_allow_html=True
        )
    with c3:
        if st.button("Masuk", key="nav_login", use_container_width=True):
            go("login")

def footer():
    st.markdown("""
    <div class="footer">
      <div class="brand">Collab<span>.</span></div>
      <div>Ekosistem kolaborasi mahasiswa lintas jurusan</div>
      <div class="footer-links"><a href="#tentang">Tentang</a><a href="#fitur">Fitur</a><a href="#proyek">Proyek</a></div>
      <small>© 2026 Collab. Prototype aplikasi kolaborasi kampus.</small>
    </div>
    """, unsafe_allow_html=True)

def landing():
    header()

    # HERO
    st.markdown("""
    <section class="hero" id="tentang">
      <div class="eyebrow">🎓 Platform Kolaborasi Mahasiswa No. 1 di Indonesia</div>
      <h1>Find the Right People.<br><span>Build Something Great.</span></h1>
      <p>Hubungkan mahasiswa lintas jurusan berdasarkan keahlian, minat, dan kebutuhan proyek nyata — dari tugas kuliah, lomba nasional, riset, hingga rintisan startup kampus.</p>
    </section>
    """, unsafe_allow_html=True)
    b1, b2, spacer = st.columns([1.25, 1.25, 2.5])
    with b1:
        if st.button("Temukan Tim Sekarang  →", key="hero_find", type="primary", use_container_width=True):
            go("login")
    with b2:
        if st.button("◎  Eksplorasi Proyek", key="hero_explore", use_container_width=True):
            go("login")

    st.markdown("""
    <div class="stats" id="ekosistem">
      <div><strong>1.000+</strong><span>Mahasiswa Aktif</span></div>
      <div><strong>200+</strong><span>Proyek Terbuka</span></div>
      <div><strong>20+</strong><span>Program Studi</span></div>
      <div><strong>50+</strong><span>Kampus Mitra</span></div>
    </div>
    """, unsafe_allow_html=True)

    # recommendation showcase
    st.markdown("""
    <div class="showcase">
      <div class="showcase-top"><b>Rekomendasi Tim: Inovasi PKM-KC 2025</b> <span>✦ Algoritma Pencocokan Aktif</span></div>
      <div class="people-grid">
        <div class="person"><div class="person-head"><div class="avatar blue">AP</div><div><b>Arya Prasetyo</b><small>Teknik Informatika • Univ. Indonesia</small></div><em>98% Match</em></div><div class="tags"><i>Fullstack</i><i>Python</i><i>FastAPI</i></div><small class="muted">Keahlian utama: pengembangan aplikasi dan integrasi API</small></div>
        <div class="person"><div class="person-head"><div class="avatar purple">CA</div><div><b>Clarissa Amanda</b><small>Desain Komunikasi Visual • ITB</small></div><em class="purple-text">94% Match</em></div><div class="tags"><i>UI/UX</i><i>Figma</i><i>Blender</i></div><small class="muted">Keahlian utama: desain produk dan visualisasi</small></div>
        <div class="person"><div class="person-head"><div class="avatar green">FR</div><div><b>Farhan Ramadhan</b><small>Manajemen Bisnis • UGM</small></div><em class="green-text">91% Match</em></div><div class="tags"><i>Pitch Deck</i><i>Finansial</i><i>Go-To-Market</i></div><small class="muted">Keahlian utama: strategi bisnis dan riset pasar</small></div>
      </div>
      <div class="project-strip"><span>🌱 <b>Proyek: EcoSmart Tracker IoT Mobile</b><small>Membutuhkan Mobile Developer & Marketing Lead</small></span><span class="open-tag">● Membuka Rekrutmen</span></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <section class="section" id="masalah">
      <div class="section-kicker">TANTANGAN KOLABORASI KAMPUS</div>
      <h2>Kenapa kolaborasi lintas jurusan sering kali sulit?</h2>
      <p class="section-intro">Potensi mahasiswa Indonesia luar biasa, tetapi sistem komunikasi antar fakultas masih terisolasi dalam sekat masing-masing.</p>
      <div class="three-grid">
        <article class="info-card"><div class="icon-box pink">👥</div><h3>Sulit Mencari Rekan Beda Jurusan</h3><p>Lingkaran pertemanan umumnya terbatas hanya di kelas atau fakultas sendiri. Mahasiswa teknik bingung mencari desainer, begitu pula anak bisnis yang kesulitan mencari developer.</p><label>↗ Terisolasi di gelembung fakultas</label></article>
        <article class="info-card"><div class="icon-box violet">✦</div><h3>Keahlian Tidak Terpetakan</h3><p>Tidak ada basis data terbuka untuk mengetahui siapa yang mahir riset pasar, mahir Figma, atau jago machine learning. Informasi hanya beredar via grup WhatsApp acak.</p><label>⌁ Keahlian luput terdeteksi</label></article>
        <article class="info-card"><div class="icon-box blue">⚑</div><h3>Peluang Terbuang Sia-sia</h3><p>Banyak ide kompetisi gemilang, proposal PKM, hingga skripsi inovatif gagal direalisasikan hanya karena kekurangan satu peran krusial di saat tenggat mendekat.</p><label>↗ Ide hebat batal berkompetisi</label></article>
      </div>
    </section>
    """, unsafe_allow_html=True)

    st.markdown("""
    <section class="section soft" id="panduan">
      <div class="section-kicker">SOLUSI TERPADU</div>
      <h2>Cara Kerja Collab — 4 Langkah Mudah</h2>
      <p class="section-intro">Dirancang untuk mempercepat perakitan tim riset dan proyek tanpa birokrasi berbelit.</p>
      <div class="four-grid">
        <article class="step-card"><b class="step-no">1</b><h3>Buat Profil Kampus</h3><p>Verifikasi status mahasiswa aktif menggunakan email resmi universitas atau kartu tanda mahasiswa.</p><small>✓ Verifikasi Otomatis</small></article>
        <article class="step-card"><b class="step-no violet-bg">2</b><h3>Tambah Keahlian & Minat</h3><p>Pilih daftar skill teknis, portofolio link, software tools, serta kategori kompetisi yang ingin kamu ikuti.</p><small>⌘ Katalog Skill Fleksibel</small></article>
        <article class="step-card"><b class="step-no green-bg">3</b><h3>Temukan Orang / Proyek</h3><p>Algoritma rekomendasi menyandingkan kebutuhan peran dengan profil dan keahlianmu.</p><small>✦ Match Score Pintar</small></article>
        <article class="step-card"><b class="step-no dark-bg">4</b><h3>Kolaborasi & Wujudkan</h3><p>Gunakan ruang obrolan terintegrasi, kelola peran proyek, dan bangun portofolio multidisiplin.</p><small>↗ Siap Meluncur</small></article>
      </div>
    </section>
    """, unsafe_allow_html=True)

    st.markdown("""
    <section class="section" id="fitur">
      <div class="section-kicker">FITUR KOMPREHENSIF</div>
      <h2>Fitur Unggulan Mahasiswa</h2>
      <p class="section-intro">Semua instrumen yang kamu perlukan untuk menemukan sinergi tim terbaik dan memenangkan perlombaan impian.</p>
      <div class="feature-grid">
        <article class="feature-card"><div class="feature-icon">✣</div><h3>Skill-Based Matching</h3><p>Pencocokan akurat berbasis kompetensi nyata, software mastery, serta kebutuhan spesifik posisi yang dicari di dalam tim.</p></article>
        <article class="feature-card"><div class="feature-icon purple-text">♧</div><h3>Project Discovery</h3><p>Eksplorasi kurasi proyek kompetisi seperti PKM, Gemastik, Hackathon, tugas akhir multidisiplin, hingga validasi ide startup.</p></article>
        <article class="feature-card"><div class="feature-icon green-text">▣</div><h3>Student Portfolios</h3><p>Pamerkan portofolio visual, repositori kode, dan riwayat kolaborasi proyek nyata yang dapat diverifikasi.</p></article>
        <article class="feature-card"><div class="feature-icon">⌘</div><h3>Cross-Major Networking</h3><p>Jaringan luas tanpa hambatan antar fakultas teknik, ekonomi bisnis, desain kreatif, kedokteran, hingga sosial humaniora.</p></article>
        <article class="feature-card"><div class="feature-icon purple-text">▤</div><h3>Chat & Diskusi Tim</h3><p>Komunikasi instan dan pertukaran berkas ide langsung di dalam platform tanpa harus membagikan kontak pribadi.</p></article>
        <article class="feature-card"><div class="feature-icon green-text">◉</div><h3>Verifikasi Profil & Kampus</h3><p>Lencana resmi status mahasiswa aktif demi keamanan ekosistem kolaborasi yang terpercaya dan bebas profil anonim palsu.</p></article>
      </div>
    </section>
    """, unsafe_allow_html=True)

    st.markdown("""
    <section class="section projects" id="proyek">
      <div class="project-heading"><div><div class="section-kicker">KOLABORASI DIMULAI DI SINI</div><h2>Proyek Populer Menanti Rekan Tim</h2><p>Gabung sekarang dan bawa ide brilian menjadi kenyataan kompetisi.</p></div><span class="project-count">48 Proyek Aktif</span></div>
      <div class="three-grid">
        <article class="project-card"><span class="category">Startup Kampus</span><span class="match">95% Cocok</span><h3>NutriCare: AI Dietitian Mahasiswa</h3><p>Aplikasi pemantau gizi hemat biaya untuk mahasiswa rantau berbasis deep learning.</p><small>Dicari: UI/UX Designer & Data Analyst</small><div class="project-bottom">2/5 Anggota Terisi <b>Sisa 14 Hari</b></div></article>
        <article class="project-card"><span class="category violet-bg">Hackathon</span><span class="match">92% Cocok</span><h3>FinYouth: Literasi Keuangan Gamified</h3><p>Platform simulasi investasi mikro dan edukasi keuangan untuk generasi muda.</p><small>Dicari: Flutter Developer & Marketing</small><div class="project-bottom">3/5 Anggota Terisi <b>Sisa 20 Hari</b></div></article>
        <article class="project-card"><span class="category green-bg">Riset PKM</span><span class="match">91% Cocok</span><h3>BioSensor Limbah Tambang Emas</h3><p>Detektor merkuri terintegrasi IoT untuk kawasan pesisir sungai pedalaman.</p><small>Dicari: Teknik Elektro & Kimia</small><div class="project-bottom">3/5 Anggota Terisi <b>Sisa 30 Hari</b></div></article>
      </div>
    </section>
    """, unsafe_allow_html=True)

    st.markdown("""
    <section class="final-cta">
      <div class="section-kicker light">100% GRATIS UNTUK SELURUH MAHASISWA INDONESIA</div>
      <h2>Siap Menemukan Rekan Tim Impianmu?</h2>
      <p>Daftarkan diri dengan email kampusmu hari ini. Bergabung dengan mahasiswa lainnya dan mulai hasilkan karya membanggakan.</p>
    </section>
    """, unsafe_allow_html=True)
    cta1, cta2, _ = st.columns([1.35, 1.35, 2.3])
    with cta1:
        if st.button("Daftar Gratis dengan Email Kampus", key="cta_register", type="primary", use_container_width=True):
            go("register")
    with cta2:
        if st.button("Masuk ke Collab", key="cta_login", use_container_width=True):
            go("login")

    footer()


def auth_page(kind):
    title = "Buat akun Collab" if kind == "register" else "Selamat Datang Kembali di Collab"
    subtitle = (
        "Mulai bangun kolaborasi lintas jurusan."
        if kind == "register"
        else "Masuk untuk melanjutkan kolaborasi proyek, lomba PKM, dan eksplorasi rekan tim."
    )

    st.markdown(
        '<div class="auth-brand">Collab<span>.</span></div>',
        unsafe_allow_html=True
    )

    left, right = st.columns([1.1, 0.9], gap="large")

    with left:
        st.markdown(
            f'<div class="auth-title"><span class="eyebrow">🎓 PORTAL MAHASISWA</span><h1>{title}</h1><p>{subtitle}</p></div>',
            unsafe_allow_html=True
        )

        with st.form(f"auth_form_{kind}"):

            if kind == "register":
                full_name = st.text_input(
                    "Nama Lengkap",
                    placeholder="Masukkan nama lengkap"
                )

            email = st.text_input(
                "Email Mahasiswa",
                placeholder="nama@mahasiswa.ac.id"
            )

            password = st.text_input(
                "Kata Sandi",
                type="password",
                placeholder="Masukkan kata sandi"
            )

            if kind == "register":
                confirm_password = st.text_input(
                    "Konfirmasi Kata Sandi",
                    type="password",
                    placeholder="Masukkan ulang kata sandi"
                )

                campus = st.text_input(
                    "Universitas",
                    placeholder="Nama universitas"
                )

                agree = st.checkbox(
                    "Saya menyetujui syarat dan ketentuan Collab"
                )
            else:
                remember = st.checkbox("Ingat saya")

            submitted = st.form_submit_button(
                "Daftar Akun Collab" if kind == "register"
                else "Masuk ke Akun Collab →",
                use_container_width=True,
                type="primary"
            )

            if submitted:

                if not email or not password:
                    st.error("Email dan kata sandi wajib diisi.")

                elif "@" not in email or "." not in email:
                    st.error("Format email tidak valid.")

                elif len(password) < 8:
                    st.error("Kata sandi minimal 8 karakter.")

                elif kind == "register":

                    if not full_name.strip() or not campus.strip():
                        st.error("Nama lengkap dan universitas wajib diisi.")

                    elif password != confirm_password:
                        st.error("Konfirmasi kata sandi tidak cocok.")

                    elif not agree:
                        st.error("Kamu harus menyetujui syarat dan ketentuan.")

                    else:
                        try:
                            supabase.auth.sign_up({
                                "email": email.strip(),
                                "password": password,
                                "options": {
                                    "data": {
                                        "full_name": full_name.strip(),
                                        "campus": campus.strip()
                                    }
                                }
                            })

                            st.success(
                                "Pendaftaran berhasil! "
                                "Silakan periksa email untuk verifikasi akun."
                            )

                        except Exception as e:
                            st.error(f"Pendaftaran gagal: {e}")

                else:
                    try:
                        response = supabase.auth.sign_in_with_password({
                            "email": email.strip(),
                            "password": password
                        })

                        if response.user:
                            st.session_state.user = {
                                "id": response.user.id,
                                "email": response.user.email
                            }

                            st.session_state.page = "dashboard"
                            st.rerun()

                        else:
                            st.error("Login gagal. Periksa email dan kata sandi.")

                    except Exception as e:
                        st.error(
                            f"Login gagal: {e}"
                        )

        if kind == "login":
            if st.button("Lupa kata sandi?"):
                st.info(
                    "Fitur pemulihan kata sandi akan kita aktifkan "
                    "pada tahap berikutnya."
                )

            st.markdown("Belum punya akun Collab?")

            if st.button("Daftar akun baru"):
                go("register")

        else:
            st.markdown("Sudah memiliki akun Collab?")

            if st.button("Masuk ke akun"):
                go("login")

        if st.button("← Kembali ke Landing Page"):
            go("landing")

    with right:
        st.markdown("""
        <div class="auth-side">
          <div class="section-kicker">EKOSISTEM AKTIF</div>
          <h2>1.240+ Mahasiswa Telah Berkolaborasi</h2>
          <p>Terhubung dari berbagai universitas dalam proyek kompetisi nasional dan inkubasi startup kampus.</p>

          <div class="bar-row">
            <span>Teknologi & Informatika</span>
            <b>42%</b>
            <div class="bar"><i style="width:42%"></i></div>
          </div>

          <div class="bar-row">
            <span>Desain Produk & UI/UX</span>
            <b>31%</b>
            <div class="bar"><i style="width:31%"></i></div>
          </div>

          <div class="bar-row">
            <span>Bisnis, Pitching & Riset</span>
            <b>27%</b>
            <div class="bar"><i style="width:27%"></i></div>
          </div>

          <blockquote>
            “Menemukan partner yang punya visi dan komitmen jadi jauh lebih terarah.”
            <br>
            <b>— Rian Pratama, Ketua Tim PKM-KC</b>
          </blockquote>
        </div>
        """, unsafe_allow_html=True)




def find_friends_page():

    user = st.session_state.get("user", {})
    current_user_id = user.get("id")

    try:
        response = (
            supabase.table("profiles")
            .select("*")
            .execute()
        )

        profiles = response.data or []

        # Menghilangkan profil sendiri
        profiles = [
            p for p in profiles
            if p.get("id") != current_user_id
        ]

        # Fungsi untuk memastikan data berbentuk list
        def to_list(value):
            if isinstance(value, list):
                return value
            if isinstance(value, str) and value.strip():
                return [value]
            return []

        # Mengambil pilihan filter
        majors = sorted(set(
            p.get("major")
            for p in profiles
            if p.get("major")
        ))

        campuses = sorted(set(
            p.get("campus")
            for p in profiles
            if p.get("campus")
        ))

        semesters = sorted(set(
            p.get("semester")
            for p in profiles
            if p.get("semester") is not None
        ))

        availability_options = sorted(set(
            p.get("availability")
            for p in profiles
            if p.get("availability")
        ))

        all_skills = []
        all_interests = []

        for p in profiles:
            all_skills.extend(to_list(p.get("skills")))
            all_interests.extend(to_list(p.get("interests")))

        all_skills = sorted(set(all_skills))
        all_interests = sorted(set(all_interests))

        # HEADER HALAMAN
        st.markdown(
            "<div style='background:linear-gradient(110deg,#ffffff,#eef1ff);"
            "padding:28px;border-radius:16px;margin-bottom:20px;"
            "border:1px solid #e8eaff;'>"
            "<div style='color:#5367d8;font-size:12px;font-weight:700;"
            "letter-spacing:1px;'>JEJARING LINTAS KAMPUS</div>"
            "</div>",
            unsafe_allow_html=True
        )

        st.markdown("## Eksplorasi Mahasiswa Berbakat")

        st.write(
            "Temukan rekan tim dari berbagai fakultas dan jurusan "
            "untuk kompetisi, PKM, riset, atau membangun startup bersama."
        )

        # PENCARIAN
        search = st.text_input(
            "Cari mahasiswa",
            placeholder="Cari nama, keahlian, minat, atau jurusan..."
        )

        # REKOMENDASI CEPAT
        st.caption("REKOMENDASI CEPAT")

        quick_major = st.radio(
            "Pilih jurusan",
            ["Semua Jurusan"] + majors,
            horizontal=True,
            label_visibility="collapsed"
        )

        st.divider()

        # FILTER DAN HASIL
        filter_col, result_col = st.columns(
            [1, 3],
            gap="large"
        )

        with filter_col:

            st.subheader("Filter Pencarian")

            campus_filter = st.selectbox(
                "Kampus Mahasiswa",
                ["Semua Kampus"] + campuses
            )

            semester_filter = st.selectbox(
                "Semester",
                ["Semua Semester"] + semesters
            )

            skill_filter = st.selectbox(
                "Keahlian Populer",
                ["Semua Keahlian"] + all_skills
            )

            availability_filter = st.selectbox(
                "Ketersediaan Kolaborasi",
                ["Semua Ketersediaan"] + availability_options
            )

            st.caption(
                "Filter akan menyesuaikan dengan data profil mahasiswa."
            )

        # PROSES FILTER
        filtered_profiles = profiles.copy()

        if search:
            keyword = search.lower()

            filtered_profiles = [
                p for p in filtered_profiles
                if keyword in (p.get("full_name") or "").lower()
                or keyword in (p.get("major") or "").lower()
                or keyword in (p.get("campus") or "").lower()
                or any(
                    keyword in item.lower()
                    for item in to_list(p.get("skills"))
                    if isinstance(item, str)
                )
                or any(
                    keyword in item.lower()
                    for item in to_list(p.get("interests"))
                    if isinstance(item, str)
                )
            ]

        if quick_major != "Semua Jurusan":
            filtered_profiles = [
                p for p in filtered_profiles
                if p.get("major") == quick_major
            ]

        if campus_filter != "Semua Kampus":
            filtered_profiles = [
                p for p in filtered_profiles
                if p.get("campus") == campus_filter
            ]

        if semester_filter != "Semua Semester":
            filtered_profiles = [
                p for p in filtered_profiles
                if p.get("semester") == semester_filter
            ]

        if skill_filter != "Semua Keahlian":
            filtered_profiles = [
                p for p in filtered_profiles
                if skill_filter in to_list(p.get("skills"))
            ]

        if availability_filter != "Semua Ketersediaan":
            filtered_profiles = [
                p for p in filtered_profiles
                if (p.get("availability") or "Belum diatur")
                == availability_filter
            ]

        with result_col:

            # JUMLAH DAN PENGURUTAN
            top_col1, top_col2 = st.columns([2, 1])

            with top_col1:
                st.markdown(
                    f"### {len(filtered_profiles)} Mahasiswa"
                )
                st.caption(
                    "Temukan mahasiswa berdasarkan profil dan keahliannya."
                )

            with top_col2:
                sort_option = st.selectbox(
                    "Urutkan",
                    ["Nama A-Z", "Nama Z-A"]
                )

            if sort_option == "Nama A-Z":
                filtered_profiles.sort(
                    key=lambda p: (
                        p.get("full_name") or ""
                    ).lower()
                )
            else:
                filtered_profiles.sort(
                    key=lambda p: (
                        p.get("full_name") or ""
                    ).lower(),
                    reverse=True
                )

            st.divider()

            if not filtered_profiles:
                st.info(
                    "Belum ada mahasiswa yang sesuai dengan pencarian."
                )

            # KARTU MAHASISWA
            else:

                for i in range(0, len(filtered_profiles), 2):

                    card_cols = st.columns(2, gap="medium")

                    for j in range(2):

                        index = i + j

                        if index >= len(filtered_profiles):
                            break

                        profile = filtered_profiles[index]

                        with card_cols[j]:

                            with st.container(border=True):

                                name = (
                                    profile.get("full_name")
                                    or "Tanpa Nama"
                                )

                                campus = (
                                    profile.get("campus")
                                    or "Kampus belum diisi"
                                )

                                major = (
                                    profile.get("major")
                                    or "Jurusan belum diisi"
                                )

                                bio = (
                                    profile.get("bio")
                                    or "Mahasiswa ini belum menambahkan deskripsi diri."
                                )

                                skills = to_list(profile.get("skills"))
                                interests = to_list(profile.get("interests"))

                                semester = profile.get("semester")
                                availability = (
                                    profile.get("availability")
                                    or "Belum diatur"
                                )

                                # INISIAL NAMA
                                initials = "".join(
                                    word[0].upper()
                                    for word in name.split()
                                    if word
                                )[:2]

                                st.markdown(
                                    f"""
                                    <div style="
                                        display:flex;
                                        align-items:center;
                                        gap:12px;
                                        margin-bottom:12px;
                                    ">
                                        <div style="
                                            width:46px;
                                            height:46px;
                                            min-width:46px;
                                            border-radius:50%;
                                            background:#e9edff;
                                            color:#5268d8;
                                            display:flex;
                                            align-items:center;
                                            justify-content:center;
                                            font-weight:700;
                                            font-size:16px;
                                        ">
                                            {initials}
                                        </div>
                                        <div>
                                            <div style="
                                                font-size:16px;
                                                font-weight:700;
                                                color:#20243a;
                                            ">
                                                {name}
                                            </div>
                                            <div style="
                                                font-size:12px;
                                                color:#747b90;
                                            ">
                                                {major}
                                            </div>
                                        </div>
                                    </div>
                                    """,
                                    unsafe_allow_html=True
                                )

                                st.caption(f"🏫 {campus}")

                                st.caption(
                                    f"📚 Semester: {semester if semester else 'Belum diisi'}"
                                )

                                st.caption(
                                    f"🤝 Ketersediaan: {availability}"
                                )

                                st.write("")

                                st.write(bio)

                                st.markdown("**Keahlian:**")

                                if skills:
                                    st.caption(" · ".join(skills))
                                else:
                                    st.caption(
                                        "Belum ada keahlian yang ditambahkan."
                                    )

                                st.markdown("**Minat:**")

                                if interests:
                                    st.caption(" · ".join(interests))
                                else:
                                    st.caption(
                                        "Belum ada minat yang ditambahkan."
                                    )

                                with st.expander("Lihat detail profil"):
                                    st.write("**Nama:**", name)
                                    st.write("**Jurusan:**", major)
                                    st.write("**Kampus:**", campus)
                                    st.write(
                                        "**Semester:**",
                                        semester if semester else "Belum diisi"
                                    )
                                    st.write(
                                        "**Ketersediaan:**",
                                        availability
                                    )
                                    st.write(
                                        "**Keahlian:**",
                                        ", ".join(skills) if skills else "-"
                                    )
                                    st.write(
                                        "**Minat:**",
                                        ", ".join(interests) if interests else "-"
                                    )
                                    st.write("**Tentang Saya:**", bio)


                                if st.button(
                                    "Ajak Kolaborasi",
                                    key=f"invite_{profile.get('id')}",
                                    use_container_width=True
                                ):
                                    try:
                                        receiver_id = profile.get("id")

                                        # Memeriksa apakah permintaan pending sudah ada
                                        existing = (
                                            supabase.table("collaboration_requests")
                                            .select("id")
                                            .eq("sender_id", current_user_id)
                                            .eq("receiver_id", receiver_id)
                                            .eq("status", "pending")
                                            .execute()
                                        )

                                        if existing.data:
                                            st.warning("Kamu sudah mengirim permintaan kepada mahasiswa ini.")

                                        else:
                                            supabase.table("collaboration_requests").insert({
                                                "sender_id": current_user_id,
                                                "receiver_id": receiver_id,
                                                "message": "",
                                                "status": "pending"
                                            }).execute()

                                            st.success("Permintaan kolaborasi berhasil dikirim!")

                                    except Exception as e:
                                        st.error(f"Gagal mengirim permintaan: {e}")


            st.divider()

            st.caption(
                f"Menampilkan {len(filtered_profiles)} dari "
                f"{len(profiles)} mahasiswa yang terdaftar."
            )

    except Exception as e:
        st.error(
            f"Gagal mengambil data mahasiswa: {e}"
        )




def profile_page():

    st.title("Profil Saya")
    st.write("Lengkapi profilmu agar mahasiswa lain bisa mengenalmu.")

    user = st.session_state.get("user", {})
    current_user_id = user.get("id")

    if not current_user_id:
        st.error("Data pengguna tidak ditemukan. Silakan login kembali.")
        return

    try:
        response = (
            supabase.table("profiles")
            .select("*")
            .eq("id", current_user_id)
            .execute()
        )

        profile = response.data[0] if response.data else {}

        # Mengambil data profil yang sudah tersimpan
        full_name = profile.get("full_name") or ""
        campus = profile.get("campus") or ""
        major = profile.get("major") or ""
        bio = profile.get("bio") or ""
        skills = profile.get("skills") or []
        interests = profile.get("interests") or []
        semester = profile.get("semester")
        availability = profile.get("availability") or "Belum diatur"

        semester_options = ["Pilih semester"] + [
            str(i) for i in range(1, 15)
        ]

        semester_index = 0
        if semester is not None and str(semester) in semester_options:
            semester_index = semester_options.index(str(semester))

        availability_options = [
            "Belum diatur",
            "Tersedia untuk kolaborasi",
            "Sedang sibuk"
        ]

        if availability not in availability_options:
            availability = "Belum diatur"

        st.subheader("Informasi Pribadi")

        with st.form("profile_form"):

            name_input = st.text_input(
                "Nama Lengkap",
                value=full_name
            )

            campus_input = st.text_input(
                "Kampus",
                value=campus
            )

            major_input = st.text_input(
                "Jurusan",
                value=major,
                placeholder="Contoh: Teknik Informatika"
            )

            semester_input = st.selectbox(
                "Semester",
                options=semester_options,
                index=semester_index
            )

            skills_input = st.text_input(
                "Keahlian",
                value=", ".join(skills),
                placeholder="Contoh: Python, UI/UX, Networking"
            )

            interests_input = st.text_input(
                "Minat",
                value=", ".join(interests),
                placeholder="Contoh: Cyber Security, Web Development"
            )

            availability_input = st.selectbox(
                "Ketersediaan Kolaborasi",
                options=availability_options,
                index=availability_options.index(availability)
            )

            bio_input = st.text_area(
                "Tentang Saya",
                value=bio,
                placeholder="Ceritakan sedikit tentang dirimu..."
            )

            submitted = st.form_submit_button(
                "Simpan Perubahan",
                use_container_width=True
            )

            if submitted:

                if not name_input.strip() or not campus_input.strip():
                    st.error("Nama lengkap dan kampus wajib diisi.")

                else:

                    skills_list = [
                        skill.strip()
                        for skill in skills_input.split(",")
                        if skill.strip()
                    ]

                    interests_list = [
                        interest.strip()
                        for interest in interests_input.split(",")
                        if interest.strip()
                    ]

                    semester_value = (
                        int(semester_input)
                        if semester_input != "Pilih semester"
                        else None
                    )

                    profile_data = {
                        "id": current_user_id,
                        "full_name": name_input.strip(),
                        "campus": campus_input.strip(),
                        "major": major_input.strip(),
                        "semester": semester_value,
                        "skills": skills_list,
                        "interests": interests_list,
                        "availability": availability_input,
                        "bio": bio_input.strip()
                    }

                    try:
                        supabase.table("profiles").upsert(
                            profile_data
                        ).execute()

                        st.success("Profil berhasil diperbarui!")
                        st.rerun()

                    except Exception as e:
                        st.error(f"Gagal menyimpan profil: {e}")

    except Exception as e:
        st.error(f"Gagal mengambil data profil: {e}")


def find_projects_page():

    user = st.session_state.get("user", {})
    current_user_id = user.get("id")

    st.title("🚀 Temukan Proyek")
    st.caption("Temukan peluang kolaborasi dan bergabung dengan proyek mahasiswa lainnya.")

    # TAB HALAMAN
    tab_explore, tab_create = st.tabs([
        "🔎 Jelajahi Proyek",
        "+ Buat Proyek"
    ])

    # =====================================
    # TAB JELAJAHI PROYEK
    # =====================================
    with tab_explore:

        try:
            response = (
                supabase.table("projects")
                .select("*")
                .eq("status", "open")
                .order("created_at", desc=True)
                .execute()
            )

            projects = response.data or []

            if not projects:
                st.info("Belum ada proyek yang tersedia. Jadilah yang pertama membuat proyek!")
            else:

                # Mengambil profil pemilik proyek
                owner_ids = list(set(
                    project["owner_id"] for project in projects
                ))

                profile_response = (
                    supabase.table("profiles")
                    .select("id, full_name, campus, major")
                    .in_("id", owner_ids)
                    .execute()
                )

                owner_profiles = {
                    profile["id"]: profile
                    for profile in (profile_response.data or [])
                }

                # Mengambil pengajuan milik pengguna saat ini
                application_response = (
                    supabase.table("project_applications")
                    .select("project_id, status")
                    .eq("applicant_id", current_user_id)
                    .in_("project_id", [p["id"] for p in projects])
                    .execute()
                )

                my_applications = {
                    item["project_id"]: item["status"]
                    for item in (application_response.data or [])
                }

                # PENCARIAN DAN FILTER
                search = st.text_input(
                    "Cari Proyek",
                    placeholder="Masukkan nama proyek atau keahlian..."
                )

                categories = ["Semua Kategori"] + sorted(set(
                    p["category"] for p in projects if p.get("category")
                ))

                selected_category = st.selectbox(
                    "Filter Kategori",
                    categories
                )

                filtered_projects = []

                for project in projects:

                    keyword = search.lower()

                    searchable = (
                        project.get("title", "") + " " +
                        project.get("description", "") + " " +
                        " ".join(project.get("required_skills") or [])
                    ).lower()

                    if keyword and keyword not in searchable:
                        continue

                    if (
                        selected_category != "Semua Kategori"
                        and project.get("category") != selected_category
                    ):
                        continue

                    filtered_projects.append(project)

                st.caption(
                    f"Menampilkan {len(filtered_projects)} proyek."
                )

                if not filtered_projects:
                    st.warning("Tidak ada proyek yang sesuai dengan pencarian.")

                # MENAMPILKAN KARTU PROYEK
                for project in filtered_projects:

                    owner = owner_profiles.get(project["owner_id"], {})
                    owner_name = owner.get("full_name") or "Mahasiswa"
                    owner_campus = owner.get("campus") or "Kampus belum diisi"

                    skills = project.get("required_skills") or []
                    skills_text = ", ".join(skills) if skills else "Belum ditentukan"

                    deadline = project.get("deadline") or "Tidak ditentukan"

                    with st.container(border=True):

                        st.markdown(f"### {project['title']}")
                        st.caption(
                            f"{project['category']} • Dibuat oleh {owner_name}"
                        )

                        st.write(project["description"])

                        st.markdown(f"**Kampus:** {owner_campus}")
                        st.markdown(f"**Keahlian yang dibutuhkan:** {skills_text}")
                        st.markdown(f"**Kapasitas maksimal:** {project['max_members']} anggota")
                        st.markdown(f"**Batas pendaftaran:** {deadline}")

                        if project["owner_id"] == current_user_id:

                            st.info("Ini adalah proyek yang kamu buat.")

                        elif project["id"] in my_applications:

                            status = my_applications[project["id"]]

                            if status == "pending":
                                st.warning("Pengajuanmu sedang menunggu respons pemilik proyek.")
                            elif status == "accepted":
                                st.success("Pengajuanmu telah diterima.")
                            elif status == "rejected":
                                st.error("Pengajuanmu ditolak.")

                        else:

                            with st.form(
                                key=f"apply_project_{project['id']}"
                            ):

                                application_message = st.text_area(
                                    "Pesan untuk pemilik proyek",
                                    placeholder="Perkenalkan dirimu dan jelaskan alasan ingin bergabung...",
                                    key=f"message_{project['id']}"
                                )

                                submit_application = st.form_submit_button(
                                    "Ajukan Bergabung",
                                    use_container_width=True
                                )

                                if submit_application:

                                    try:
                                        supabase.table(
                                            "project_applications"
                                        ).insert({
                                            "project_id": project["id"],
                                            "applicant_id": current_user_id,
                                            "message": application_message.strip()
                                        }).execute()

                                        st.success("Pengajuan berhasil dikirim!")
                                        st.rerun()

                                    except Exception as e:
                                        st.error(f"Gagal mengirim pengajuan: {e}")

        except Exception as e:
            st.error(f"Gagal mengambil data proyek: {e}")

    # =====================================
    # TAB BUAT PROYEK
    # =====================================
    with tab_create:

        st.subheader("Publikasikan Proyek Baru")
        st.write("Isi informasi berikut agar mahasiswa lain dapat menemukan proyekmu.")

        with st.form("create_project_form", clear_on_submit=True):

            title = st.text_input(
                "Nama Proyek",
                placeholder="Contoh: Aplikasi Monitoring Kualitas Udara"
            )

            category = st.selectbox(
                "Kategori Proyek",
                [
                    "PKM",
                    "Hackathon",
                    "Startup Kampus",
                    "Riset",
                    "Tugas Kuliah",
                    "Lainnya"
                ]
            )

            description = st.text_area(
                "Deskripsi Proyek",
                placeholder="Jelaskan tujuan, ide, dan gambaran proyekmu..."
            )

            skills = st.text_input(
                "Keahlian yang Dibutuhkan",
                placeholder="Contoh: Python, UI/UX Design, Flutter"
            )

            max_members = st.number_input(
                "Kapasitas Maksimal Anggota",
                min_value=2,
                max_value=50,
                value=5,
                step=1
            )

            deadline = st.date_input(
                "Batas Pendaftaran",
                value=date.today()
            )

            submit_project = st.form_submit_button(
                "Publikasikan Proyek",
                use_container_width=True,
                type="primary"
            )

            if submit_project:

                if not title.strip():
                    st.warning("Nama proyek wajib diisi.")

                elif not description.strip():
                    st.warning("Deskripsi proyek wajib diisi.")

                elif deadline < date.today():
                    st.warning("Batas pendaftaran tidak boleh di tanggal yang sudah lewat.")

                else:

                    try:
                        required_skills = [
                            skill.strip()
                            for skill in skills.split(",")
                            if skill.strip()
                        ]

                        supabase.table("projects").insert({
                            "owner_id": current_user_id,
                            "title": title.strip(),
                            "category": category,
                            "description": description.strip(),
                            "required_skills": required_skills,
                            "max_members": int(max_members),
                            "deadline": deadline.isoformat(),
                            "status": "open"
                        }).execute()

                        st.success("Proyek berhasil dipublikasikan!")
                        st.rerun()

                    except Exception as e:
                        st.error(f"Gagal membuat proyek: {e}")


def joined_projects_page(current_user_id):

    st.subheader("Proyek yang Saya Ikuti")

    try:
        # Mengambil proyek yang diikuti pengguna
        member_response = (
            supabase.table("project_members")
            .select("project_id")
            .eq("user_id", current_user_id)
            .execute()
        )

        memberships = member_response.data or []

        if not memberships:
            st.info("Kamu belum bergabung dengan proyek mana pun.")
            return

        project_ids = list(set(
            item["project_id"] for item in memberships
        ))

        # Mengambil detail proyek
        project_response = (
            supabase.table("projects")
            .select("*")
            .in_("id", project_ids)
            .execute()
        )

        projects = project_response.data or []

        if not projects:
            st.info("Detail proyek belum tersedia.")
            return

        # Mengambil profil pemilik proyek
        owner_ids = list(set(
            project["owner_id"] for project in projects
        ))

        profile_response = (
            supabase.table("profiles")
            .select("id, full_name, campus, major")
            .in_("id", owner_ids)
            .execute()
        )

        profiles = {
            p["id"]: p
            for p in (profile_response.data or [])
        }

        for project in projects:

            owner = profiles.get(project["owner_id"], {})

            with st.container(border=True):

                st.markdown(f"### 🚀 {project['title']}")

                st.caption(
                    f"Pemilik: {owner.get('full_name') or 'Mahasiswa'}"
                )

                st.write(project.get("description", ""))

                st.write(
                    f"**Kategori:** {project.get('category', '-')}"
                )

                st.success("Kamu sudah menjadi anggota proyek ini.")

    except Exception as e:
        st.error(f"Gagal mengambil proyek yang diikuti: {e}")

def dashboard_page():
    email = st.session_state.user["email"]
    nama = email.split("@")[0].replace(".", " ").title()

    # ---------- SIDEBAR ----------
    st.sidebar.markdown(
        '<h1 style="color:#2563EB;">Collab<span style="color:#111827;">.</span></h1>',
        unsafe_allow_html=True
    )

    st.sidebar.caption("PLATFORM KOLABORASI MAHASISWA")
    st.sidebar.divider()

    menu = st.sidebar.radio(
        "MENU UTAMA",
        [
            "Beranda",
            "Temukan Teman",
            "Temukan Proyek",
            "Proyek Saya",
            "Pesan",
            "Notifikasi",
            "Profil Saya",
            "Pengaturan"
        ]
    )

    st.sidebar.divider()
    st.sidebar.caption(f"Login sebagai: {email}")

    if st.sidebar.button("Keluar", use_container_width=True):
        supabase.auth.sign_out()
        st.session_state.pop("user", None)
        st.session_state.page = "landing"
        st.rerun()

    # ---------- MENU SEMENTARA ----------
    if menu != "Beranda":
        st.title(menu)
        st.info(
            f"Fitur {menu} belum dibuat. "
            "Kita akan mengembangkannya setelah Dashboard selesai."
        )
        return

    # ---------- HEADER DASHBOARD ----------
    st.markdown(
        """
        <div style="margin-bottom:24px;">
            <span style="color:#2563EB;font-weight:700;font-size:13px;">
                AKTIF KOLABORASI SEMESTER
            </span>
            <h1 style="margin-top:8px;">Selamat Datang, """ + nama + """! 👋</h1>
            <p style="color:#64748b;">
                Temukan rekan baru dan lanjutkan perjalanan kolaborasimu bersama Collab.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2 = st.columns([1, 1])

    with col1:
        if st.button("+ Buat Proyek Baru", use_container_width=True):
            st.info("Fitur pembuatan proyek akan segera kita buat.")

    with col2:
        if st.button("Cari Rekan Tim", use_container_width=True):
            st.info("Fitur pencarian rekan tim akan segera kita buat.")

    st.divider()

    # ---------- STATISTIK ----------
    st.subheader("Ringkasan Aktivitas")

    stat1, stat2, stat3, stat4 = st.columns(4)

    stat1.metric("Proyek Aktif", "2", "Sedang berjalan")
    stat2.metric("Permintaan Koneksi", "4", "Baru")
    stat3.metric("Skor Kecocokan", "94%", "+3%")
    stat4.metric("Portofolio Dilihat", "128x", "Minggu ini")

    st.divider()

    # ---------- REKOMENDASI ----------
    st.subheader("Rekomendasi Rekan Tim")
    st.caption("Mahasiswa yang berpotensi cocok untuk berkolaborasi denganmu.")

    teman1, teman2 = st.columns(2)

    with teman1:
        st.markdown("### Nadia Safira")
        st.markdown("**96% Match**")
        st.caption("Desain Komunikasi Visual • Semester 5")
        st.write("Universitas Indonesia")
        st.write("UI/UX Design • Figma • 3D Illustration")

        if st.button("Ajak Kolaborasi", key="ajak_nadia"):
            st.info("Fitur ajakan kolaborasi akan segera dibuat.")

    with teman2:
        st.markdown("### Fajar Nugraha")
        st.markdown("**92% Match**")
        st.caption("Manajemen Bisnis • Semester 7")
        st.write("Institut Teknologi Bandung")
        st.write("Pitch Deck • Market Research • Financial Modeling")

        if st.button("Ajak Kolaborasi", key="ajak_fajar"):
            st.info("Fitur ajakan kolaborasi akan segera dibuat.")

    st.divider()

    # ---------- REKOMENDASI PROYEK ----------

def dashboard_page():

    user = st.session_state.get("user", {})
    current_user_id = user.get("id")

    # MEMPERBARUI AKTIVITAS PENGGUNA
    if current_user_id:

        now = datetime.now(timezone.utc)

        last_update_key = f"last_seen_update_{current_user_id}"
        last_update = st.session_state.get(last_update_key)

        if (
            last_update is None
            or (now - last_update).total_seconds() >= 30
        ):
            supabase.table("profiles").update({
                "last_seen": now.isoformat()
            }).eq("id", current_user_id).execute()
            

            st.session_state[last_update_key] = now

    email = st.session_state.user["email"]
    nama = email.split("@")[0].replace(".", " ").title()

    # ===== LAYOUT SIDEBAR DAN KONTEN =====
    sidebar, main = st.columns([0.19, 0.81], gap="medium")

    # ===== SIDEBAR =====
    with sidebar:

        with st.container(border=True):

            st.markdown(
                '<div class="dashboard-logo">Collab.</div>',
                unsafe_allow_html=True
            )

            menu = st.radio(
                "Navigasi",
                [
                    "Beranda",
                    "Temukan Teman",
                    "Temukan Proyek",
                    "Proyek Saya",
                    "Pesan",
                    "Notifikasi",
                    "Profil Saya",
                    "Pengaturan"
                ],
                key="dashboard_menu",
                label_visibility="collapsed"
            )

            st.divider()

            st.caption("AKUN PENGGUNA")
            st.caption(email)

            if st.button("Keluar", use_container_width=True):
                supabase.auth.sign_out()
                st.session_state.pop("user", None)
                st.session_state.page = "landing"
                st.session_state.dashboard_menu = "Beranda"
                st.rerun()

    # ===== KONTEN UTAMA =====
    with main:

        # HALAMAN TEMUKAN TEMAN
        if menu == "Temukan Teman":

            find_friends_page()

        # HALAMAN TEMUKAN PROYEK
        elif menu == "Temukan Proyek":

            find_projects_page()

        # HALAMAN PROYEK SAYA
        elif menu == "Proyek Saya":

            user = st.session_state.get("user", {})
            current_user_id = user.get("id")

            st.title("📁 Proyek Saya")
            st.caption("Kelola proyek yang kamu buat dan proyek yang kamu ikuti.")

            tab_buat, tab_ikuti = st.tabs([
                "📌 Proyek yang Saya Buat",
                "🤝 Proyek yang Saya Ikuti"
            ])

            # ==========================================
            # TAB 1: PROYEK YANG SAYA BUAT
            # ==========================================
            with tab_buat:

                st.subheader("Proyek yang Saya Buat")
                st.caption("Kelola pengajuan dan anggota dari proyek milikmu.")

                try:
                    project_response = (
                        supabase.table("projects")
                        .select("*")
                        .eq("owner_id", current_user_id)
                        .order("created_at", desc=True)
                        .execute()
                    )

                    my_projects = project_response.data or []

                    if not my_projects:
                        st.info("Kamu belum membuat proyek.")

                    else:
                        project_ids = [p["id"] for p in my_projects]

                        application_response = (
                            supabase.table("project_applications")
                            .select("*")
                            .in_("project_id", project_ids)
                            .order("created_at", desc=True)
                            .execute()
                        )

                        applications = application_response.data or []

                        member_response = (
                            supabase.table("project_members")
                            .select("*")
                            .in_("project_id", project_ids)
                            .execute()
                        )

                        members = member_response.data or []

                        applicant_ids = list(set(
                            a["applicant_id"] for a in applications
                        ))

                        member_ids = list(set(
                            m["user_id"] for m in members
                        ))

                        all_user_ids = list(set(applicant_ids + member_ids))

                        profiles = {}

                        if all_user_ids:
                            profile_response = (
                                supabase.table("profiles")
                                .select("id, full_name, campus, major, semester")
                                .in_("id", all_user_ids)
                                .execute()
                            )

                            profiles = {
                                p["id"]: p
                                for p in (profile_response.data or [])
                            }

                        for project in my_projects:

                            st.divider()
                            st.subheader(f"🚀 {project['title']}")
                            st.write(project.get("description", ""))

                            project_applications = [
                                a for a in applications
                                if a["project_id"] == project["id"]
                            ]

                            st.write(
                                f"Jumlah pengajuan: {len(project_applications)}"
                            )

                            project_members = [
                                m for m in members
                                if m["project_id"] == project["id"]
                            ]

                            total_members = len(project_members) + 1

                            st.markdown("#### 👥 Anggota Proyek")
                            st.write(f"Total anggota: {total_members}")
                            st.markdown("- **Pemilik Proyek** (Kamu)")

                            if project_members:
                                for member in project_members:
                                    profile = profiles.get(member["user_id"], {})

                                    member_name = profile.get("full_name") or "Mahasiswa"
                                    member_major = profile.get("major") or "Jurusan belum diisi"
                                    member_campus = profile.get("campus") or "Kampus belum diisi"

                                    st.markdown(
                                        f"- **{member_name}** — {member_major}, {member_campus}"
                                    )
                            else:
                                st.caption("Belum ada anggota yang bergabung.")

                            st.markdown("#### 📩 Pengajuan Mahasiswa")

                            if not project_applications:
                                st.info("Belum ada mahasiswa yang mengajukan diri.")
                                continue

                            for application in project_applications:

                                applicant = profiles.get(
                                    application["applicant_id"], {}
                                )

                                name = applicant.get("full_name") or "Mahasiswa"
                                campus = applicant.get("campus") or "Kampus belum diisi"
                                major = applicant.get("major") or "Jurusan belum diisi"
                                semester = applicant.get("semester") or "-"

                                status = application.get("status", "pending")

                                with st.container(border=True):

                                    st.markdown(f"### 👤 {name}")
                                    st.caption(
                                        f"{major} • {campus} • Semester {semester}"
                                    )

                                    st.write("**Pesan pengajuan:**")
                                    st.write(
                                        application.get("message") or "Tidak ada pesan."
                                    )

                                    if status == "pending":

                                        st.warning("Menunggu keputusan pemilik proyek.")

                                        col1, col2 = st.columns(2)

                                        with col1:
                                            if st.button(
                                                "Terima",
                                                key=f"accept_{application['id']}",
                                                use_container_width=True
                                            ):
                                                try:
                                                    supabase.table(
                                                        "project_applications"
                                                    ).update({
                                                        "status": "accepted"
                                                    }).eq(
                                                        "id", application["id"]
                                                    ).execute()

                                                    supabase.table(
                                                        "project_members"
                                                    ).upsert({
                                                        "project_id": project["id"],
                                                        "user_id": application["applicant_id"]
                                                    }, on_conflict="project_id,user_id").execute()

                                                    st.success(
                                                        "Pengajuan diterima dan mahasiswa berhasil ditambahkan sebagai anggota!"
                                                    )
                                                    st.rerun()

                                                except Exception as e:
                                                    st.error(
                                                        f"Gagal menerima pengajuan: {e}"
                                                    )

                                        with col2:
                                            if st.button(
                                                "Tolak",
                                                key=f"reject_{application['id']}",
                                                use_container_width=True
                                            ):
                                                try:
                                                    supabase.table(
                                                        "project_applications"
                                                    ).update({
                                                        "status": "rejected"
                                                    }).eq(
                                                        "id", application["id"]
                                                    ).execute()

                                                    st.success("Pengajuan ditolak.")
                                                    st.rerun()

                                                except Exception as e:
                                                    st.error(
                                                        f"Gagal menolak pengajuan: {e}"
                                                    )

                                    elif status == "accepted":
                                        st.success("Pengajuan diterima.")

                                    elif status == "rejected":
                                        st.error("Pengajuan ditolak.")

                except Exception as e:
                    st.error(f"Gagal mengambil data proyek: {e}")

            # ==========================================
            # TAB 2: PROYEK YANG SAYA IKUTI
            # ==========================================
            with tab_ikuti:

                joined_projects_page(current_user_id)



        # HALAMAN PESAN
        elif menu == "Pesan":
            st_autorefresh(
                interval=5000,
                key="chat_autorefresh"
            )

                
            user = st.session_state.get("user", {})
            current_user_id = user.get("id")

            st.title("Pesan & Diskusi")
            st.caption("Kelola percakapan dan komunikasi dengan rekan kolaborasi.")

            try:
                # Mengambil kolaborasi yang sudah diterima
                response = (
                    supabase.table("collaboration_requests")
                    .select("*")
                    .eq("status", "accepted")
                    .or_(
                        f"sender_id.eq.{current_user_id},"
                        f"receiver_id.eq.{current_user_id}"
                    )
                    .order("created_at", desc=True)
                    .execute()
                )

                collaborations = response.data or []

                # Mengambil ID mahasiswa lain
                other_ids = []

                for item in collaborations:
                    if item["sender_id"] == current_user_id:
                        other_ids.append(item["receiver_id"])
                    else:
                        other_ids.append(item["sender_id"])

                other_ids = list(set(other_ids))

                # Mengambil profil mahasiswa
                profiles = {}

                if other_ids:
                    profile_response = (
                        supabase.table("profiles")
                        .select("id, full_name, campus, major, last_seen")
                        .in_("id", other_ids)
                        .execute()
                    )

                    profiles = {
                        p["id"]: p
                        for p in (profile_response.data or [])
                    }

                # PENCARIAN KONTAK
                search_chat = st.text_input(
                    "Cari pesan, tim, atau kontak",
                    placeholder="Cari nama mahasiswa atau kampus..."
                )

                # Memfilter percakapan
                visible_collaborations = []

                for item in collaborations:

                    if item["sender_id"] == current_user_id:
                        other_id = item["receiver_id"]
                    else:
                        other_id = item["sender_id"]

                    person = profiles.get(other_id, {})

                    name = person.get("full_name") or "Mahasiswa"
                    campus = person.get("campus") or ""

                    keyword = search_chat.lower()

                    if (
                        not keyword
                        or keyword in name.lower()
                        or keyword in campus.lower()
                    ):
                        visible_collaborations.append(item)

                # MEMILIH CHAT AKTIF
                active_chat = st.session_state.get("active_chat")

                valid_chat_ids = [
                    item["id"] for item in collaborations
                ]

                if active_chat not in valid_chat_ids:
                    active_chat = (
                        collaborations[0]["id"]
                        if collaborations else None
                    )
                    st.session_state["active_chat"] = active_chat

                # DUA PANEL UTAMA
                left_panel, right_panel = st.columns(
                    [1.05, 1.75],
                    gap="medium"
                )

                # PANEL KIRI: DAFTAR PERCAKAPAN

                with left_panel:
                    st.markdown("### Percakapan")

                    if visible_collaborations:
                        for item in visible_collaborations:
                            if item["sender_id"] == current_user_id:
                                other_id = item["receiver_id"]
                            else:
                                other_id = item["sender_id"]

                            person = profiles.get(other_id, {})

                            full_name = person.get("full_name") or "Mahasiswa"
                            major = person.get("major") or person.get("campus") or "Mahasiswa"

                            initials = "".join(
                                word[0].upper()
                                for word in full_name.split()[:2]
                            )

                            request_id = item["id"]
                            is_active = st.session_state.active_chat == request_id

                            bg_color = "#e9eaff" if is_active else "#ffffff"

                            st.markdown(
                                f"""
                                <div style="
                                    display:flex;
                                    align-items:center;
                                    gap:12px;
                                    padding:12px;
                                    margin-bottom:8px;
                                    border-radius:12px;
                                    background:{bg_color};
                                    border:1px solid #e2e4f0;
                                ">
                                    <div style="
                                        width:42px;
                                        height:42px;
                                        min-width:42px;
                                        border-radius:50%;
                                        background:#dcdfff;
                                        color:#343a70;
                                        display:flex;
                                        align-items:center;
                                        justify-content:center;
                                        font-weight:700;
                                    ">
                                        {initials}
                                    </div>
                                    <div>
                                        <div style="font-weight:600;color:#20243a;">
                                            {full_name}
                                        </div>
                                        <div style="font-size:12px;color:#777b91;">
                                            {major}
                                        </div>
                                    </div>
                                </div>
                                """,
                                unsafe_allow_html=True
                            )

                            if st.button(
                                f"{initials}   {full_name}   |   {major}",
                                key=f"open_chat_{request_id}",
                                use_container_width=True
                            ):
                                st.session_state.active_chat = request_id
                                st.rerun()
                    else:
                        st.info("Belum ada percakapan.")


                # PANEL KANAN: RUANG CHAT
                with right_panel:

                    with st.container(border=True):

                        if not active_chat:

                            st.info(
                                "Belum ada percakapan. "
                                "Terima permintaan kolaborasi terlebih dahulu."
                            )

                        else:

                            selected = next(
                                (
                                    item for item in collaborations
                                    if item["id"] == active_chat
                                ),
                                None
                            )

                            if selected:

                                if selected["sender_id"] == current_user_id:
                                    other_id = selected["receiver_id"]
                                else:
                                    other_id = selected["sender_id"]

                                person = profiles.get(other_id, {})

                                other_name = (
                                    person.get("full_name")
                                    or "Mahasiswa"
                                )

                                other_major = (
                                    person.get("major")
                                    or "Jurusan belum diisi"
                                )

                                other_campus = (
                                    person.get("campus")
                                    or "Kampus belum diisi"
                                )
                                # STATUS AKTIVITAS REKAN
                                last_seen = person.get("last_seen")

                                is_online = False

                                if last_seen:
                                    last_seen_time = datetime.fromisoformat(
                                        last_seen.replace("Z", "+00:00")
                                    )

                                    time_difference = (
                                        datetime.now(timezone.utc) - last_seen_time
                                    ).total_seconds()

                                    is_online = time_difference <= 60

                                status_text = "Online" if is_online else "Offline"
                                status_color = "#16a34a" if is_online else "#888888"

                                # HEADER CHAT
                                initials = "".join(
                                    word[0].upper()
                                    for word in other_name.split()[:2]
                                )

                                st.markdown(
                                    f"""
                                    <div style="
                                        display:flex;
                                        align-items:center;
                                        gap:14px;
                                        padding:16px;
                                        background:#f1f2ff;
                                        border-radius:14px;
                                        margin-bottom:16px;
                                    ">
                                        <div style="
                                            width:48px;
                                            height:48px;
                                            min-width:48px;
                                            border-radius:50%;
                                            background:#dcdfff;
                                            color:#343a70;
                                            display:flex;
                                            align-items:center;
                                            justify-content:center;
                                            font-size:17px;
                                            font-weight:700;
                                        ">
                                            {initials}
                                        </div>
                                        <div>
                                            <div style="
                                                font-size:18px;
                                                font-weight:700;
                                                color:#20243a;
                                            ">
                                                {other_name}
                                            </div>
                                            <div style="
                                                font-size:13px;
                                                color:#777b91;
                                            ">
                                                {other_major} • {other_campus}
                                            </div>
                                            <div style="
                                                display:flex;
                                                align-items:center;
                                                gap:6px;
                                                margin-top:5px;
                                                font-size:12px;
                                                color:{status_color};
                                            ">
                                                <span style="
                                                    width:8px;
                                                    height:8px;
                                                    border-radius:50%;
                                                    background:{status_color};
                                                    display:inline-block;
                                                "></span>
                                                {status_text}
                                            </div>
                                        </div>
                                    </div>
                                    """,
                                    unsafe_allow_html=True
                                )

                                st.divider()


                                # MENGAMBIL RIWAYAT PESAN
                                message_response = (
                                    supabase.table(
                                        "collaboration_messages"
                                    )
                                    .select("*")
                                    .eq("request_id", active_chat)
                                    .order("created_at", desc=False)
                                    .execute()
                                )

                                messages = message_response.data or []

                                # MENAMPILKAN PESAN
                                if not messages:

                                    st.info(
                                        "Belum ada pesan. "
                                        "Mulai percakapan dengan mengirim pesan!"
                                    )

                                else:

                                    for msg in messages:
                                        message_text = html.escape(msg["message_text"])
                                        message_time = msg["created_at"][11:16]
                                        if msg["sender_id"] == current_user_id:

                                            st.markdown(
                                                f"""
                                                <div style="
                                                    display:flex;
                                                    justify-content:flex-end;
                                                    margin:10px 0;
                                                ">
                                                    <div style="
                                                        background:#e5e7ff;
                                                        color:#20243a;
                                                        padding:12px 16px;
                                                        border-radius:16px 16px 3px 16px;
                                                        max-width:75%;
                                                        overflow-wrap:anywhere;
                                                        font-size:14px;
                                                    ">
                                                        {message_text}
                                                        <div style="
                                                        font-size:10px;
                                                        color:#777b91;
                                                        text-align:right;
                                                        margin-top:5px;
                                                    ">
                                                        {message_time}
                                                    </div>
                                                    </div>
                                                </div>
                                                """,
                                                unsafe_allow_html=True
                                            )

                                        else:

                                            st.markdown(
                                                f"""
                                                <div style="
                                                    display:flex;
                                                    justify-content:flex-start;
                                                    margin:10px 0;
                                                ">
                                                    <div style="
                                                        background:#f1f2f6;
                                                        color:#20243a;
                                                        padding:12px 16px;
                                                        border-radius:16px 16px 16px 3px;
                                                        max-width:75%;
                                                        overflow-wrap:anywhere;
                                                        font-size:14px;
                                                    ">
                                                        {message_text}
                                                        <div style="
                                                        font-size:10px;
                                                        color:#777b91;
                                                        text-align:right;
                                                        margin-top:5px;
                                                    ">
                                                        {message_time}
                                                    </div>
                                                    </div>
                                                </div>
                                                """,
                                                unsafe_allow_html=True
                                            )


                                st.divider()

                                # FORM KIRIM PESAN
                                with st.form(
                                    key=f"chat_form_{active_chat}",
                                    clear_on_submit=True
                                ):

                                    new_message = st.text_input(
                                        "Ketik pesan",
                                        placeholder="Tulis pesan untuk rekanmu..."
                                    )

                                    send_message = st.form_submit_button(
                                        "Kirim",
                                        use_container_width=True
                                    )

                                    if send_message:

                                        if not new_message.strip():

                                            st.warning(
                                                "Pesan tidak boleh kosong."
                                            )

                                        else:

                                            supabase.table(
                                                "collaboration_messages"
                                            ).insert({
                                                "request_id": active_chat,
                                                "sender_id": current_user_id,
                                                "message_text": new_message.strip()
                                            }).execute()

                                            st.rerun()

            except Exception as e:

                st.error(
                    f"Gagal membuka halaman pesan: {e}"
                )



        # HALAMAN NOTIFIKASI
        elif menu == "Notifikasi":

            st.title("Notifikasi")
            st.write("Lihat dan kelola permintaan kolaborasi dari mahasiswa lain.")

            user = st.session_state.get("user", {})
            current_user_id = user.get("id")

            try:
                response = (
                    supabase.table("collaboration_requests")
                    .select("*")
                    .eq("receiver_id", current_user_id)
                    .order("created_at", desc=True)
                    .execute()
                )

                requests = response.data or []

                if not requests:
                    st.info("Belum ada permintaan kolaborasi.")

                else:
                    # Mengambil profil para pengirim
                    sender_ids = list(set(
                        request.get("sender_id")
                        for request in requests
                    ))

                    profiles_response = (
                        supabase.table("profiles")
                        .select("id, full_name, campus, major")
                        .in_("id", sender_ids)
                        .execute()
                    )

                    sender_profiles = {
                        p["id"]: p
                        for p in (profiles_response.data or [])
                    }

                    pending_count = sum(
                        1 for r in requests
                        if r.get("status") == "pending"
                    )

                    st.caption(f"{pending_count} permintaan menunggu respons.")

                    for request in requests:

                        sender = sender_profiles.get(
                            request.get("sender_id"), {}
                        )

                        sender_name = sender.get("full_name") or "Mahasiswa"
                        sender_campus = sender.get("campus") or "Kampus belum diisi"
                        sender_major = sender.get("major") or "Jurusan belum diisi"

                        with st.container(border=True):

                            st.subheader(sender_name)

                            st.caption(
                                f"{sender_major} | {sender_campus}"
                            )

                            st.write(
                                request.get("message")
                                or "Mengajak kamu untuk berkolaborasi."
                            )

                            status = request.get("status")

                            if status == "pending":

                                st.caption("Status: Menunggu respons")

                                col1, col2 = st.columns(2)

                                with col1:
                                    if st.button(
                                        "Terima",
                                        key=f"accept_{request['id']}",
                                        use_container_width=True
                                    ):
                                        supabase.table(
                                            "collaboration_requests"
                                        ).update({
                                            "status": "accepted"
                                        }).eq(
                                            "id", request["id"]
                                        ).eq(
                                            "status", "pending"
                                        ).execute()

                                        st.success("Permintaan kolaborasi diterima!")
                                        st.rerun()

                                with col2:
                                    if st.button(
                                        "Tolak",
                                        key=f"reject_{request['id']}",
                                        use_container_width=True
                                    ):
                                        supabase.table(
                                            "collaboration_requests"
                                        ).update({
                                            "status": "rejected"
                                        }).eq(
                                            "id", request["id"]
                                        ).eq(
                                            "status", "pending"
                                        ).execute()

                                        st.success("Permintaan kolaborasi ditolak.")
                                        st.rerun()

                            elif status == "accepted":
                                st.success("Permintaan telah diterima.")

                            elif status == "rejected":
                                st.caption("Permintaan telah ditolak.")

            except Exception as e:
                st.error(f"Gagal mengambil notifikasi: {e}")


        # HALAMAN PROFIL
        elif menu == "Profil Saya":
            profile_page()

        # HALAMAN PENGATURAN
        elif menu == "Pengaturan":

            st.title("Pengaturan")
            st.info("Halaman ini akan kita bangun pada tahap berikutnya.")

        # ===== DASHBOARD BERANDA =====
        else:

            # HEADER
            search_col, create_col = st.columns([0.78, 0.22], gap="medium")

            with search_col:
                st.text_input(
                    " ",
                    placeholder="Cari teman, keahlian, atau proyek...",
                    label_visibility="collapsed"
                )

            with create_col:
                if st.button("+ Buat Proyek", use_container_width=True):
                    st.session_state.dashboard_menu = "Temukan Proyek"
                    st.rerun()

            # WELCOME
            st.markdown(f"""
            <div class="dashboard-welcome">
                <div style="color:#059669;font-size:11px;font-weight:800;">
                    ● AKTIF KOLABORASI SEMESTER GASAL
                </div>
                <h1 style="color:#172554;margin:10px 0 5px;">
                    Selamat Pagi, {nama}! 👋
                </h1>
                <p style="color:#64748b;margin:0;">
                    Ada 3 rekomendasi rekan baru dan 2 proyek yang sangat cocok
                    dengan keahlianmu hari ini.
                </p>
            </div>
            """, unsafe_allow_html=True)

            # TOMBOL AKSI
            action1, action2, space = st.columns([0.22, 0.22, 0.56])

            with action1:
                if st.button("+ Buat Proyek Baru", use_container_width=True):
                    st.session_state.dashboard_menu = "Temukan Proyek"
                    st.rerun()

            with action2:
                if st.button("Cari Rekan Tim", use_container_width=True):
                    st.session_state.dashboard_menu = "Temukan Teman"
                    st.rerun()

            # STATISTIK
            st.markdown(
                '<div class="dashboard-section-title">Ringkasan Aktivitas</div>',
                unsafe_allow_html=True
            )

            stat_cols = st.columns(4)

            stats = [
                ("📁", "PROYEK AKTIF", "2", "Sedang jalan"),
                ("👥", "PERMINTAAN KONEKSI", "4", "Baru"),
                ("🎯", "SKOR KECOCOKAN", "94%", "+3%"),
                ("👁️", "PORTOFOLIO DILIHAT", "128x", "Minggu ini")
            ]

            for col, item in zip(stat_cols, stats):
                with col:
                    st.markdown(f"""
                    <div class="dashboard-card">
                        <div style="font-size:21px;">{item[0]}</div>
                        <div class="dashboard-stat-label">{item[1]}</div>
                        <div class="dashboard-stat-number">{item[2]}</div>
                        <div class="dashboard-muted">{item[3]}</div>
                    </div>
                    """, unsafe_allow_html=True)

            # ===== DUA KOLOM UTAMA =====
            left, right = st.columns([1.05, 0.95], gap="medium")

            # REKOMENDASI TEMAN
            with left:

                st.markdown(
                    '<div class="dashboard-section-title">👥 Rekomendasi Rekan Tim</div>',
                    unsafe_allow_html=True
                )
                st.caption("Mahasiswa yang cocok dengan kebutuhan kolaborasimu.")

                teman = [
                    ("Nadia Safira", "96%", "Desain Komunikasi Visual • Smt 5",
                     "Universitas Indonesia",
                     ["UI/UX Design", "Figma", "3D Illustration"],
                     "nadia"),
                    ("Fajar Nugraha", "92%", "Manajemen Bisnis • Smt 7",
                     "Institut Teknologi Bandung",
                     ["Pitch Deck", "Market Research", "Financial Modeling"],
                     "fajar"),
                    ("Aisyah Putri", "89%", "Sistem Informasi • Smt 3",
                     "Universitas Gadjah Mada",
                     ["QA Testing", "Python", "Database Design"],
                     "aisyah")
                ]

                for nama_teman, match, jurusan, kampus, skills, key in teman:

                    skill_html = "".join(
                        f'<span class="dashboard-tag">{skill}</span>'
                        for skill in skills
                    )

                    st.markdown(f"""
                    <div class="dashboard-card">
                        <span class="dashboard-match">{match} Match</span>
                        <h3 style="color:#172554;font-size:16px;margin:9px 0 5px;">
                            {nama_teman}
                        </h3>
                        <p style="color:#64748b;font-size:11px;margin:3px 0;">
                            {jurusan}
                        </p>
                        <p style="color:#64748b;font-size:11px;margin:3px 0;">
                            {kampus}
                        </p>
                        <div style="margin-top:8px;">{skill_html}</div>
                    </div>
                    """, unsafe_allow_html=True)

                    b1, b2 = st.columns(2)

                    with b1:
                        if st.button("Ajak Kolaborasi", key=f"ajak_{key}",
                                     use_container_width=True):
                            st.info("Fitur ajakan kolaborasi akan dibuat.")

                    with b2:
                        if st.button("Lihat Profil", key=f"profil_{key}",
                                     use_container_width=True):
                            st.info("Fitur profil mahasiswa akan dibuat.")

                # PROYEK AKTIF
                st.markdown(
                    '<div class="dashboard-section-title">📁 Proyek Aktif Saya</div>',
                    unsafe_allow_html=True
                )

                st.caption("2 Proyek Sedang Berjalan")

                st.markdown("""
                <div class="dashboard-card">
                    <span class="dashboard-match">● Aktif</span>
                    <h3 style="color:#172554;font-size:15px;">
                        EcoTrack: Aplikasi Daur Ulang Sampah Kampus
                    </h3>
                    <p>Peran: Lead Frontend Developer</p>
                    <p>Progress Proyek: 65%</p>
                </div>
                """, unsafe_allow_html=True)

                st.progress(0.65)

                st.markdown("""
                <div class="dashboard-card">
                    <span class="dashboard-match">● Sprint 1</span>
                    <h3 style="color:#172554;font-size:15px;">
                        MedConnect PKM-Karsa Cipta
                    </h3>
                    <p>Peran: Fullstack Developer</p>
                    <p>Progress Proyek: 30%</p>
                </div>
                """, unsafe_allow_html=True)

                st.progress(0.30)

            # REKOMENDASI PROYEK
            with right:

                st.markdown(
                    '<div class="dashboard-section-title">🚀 Rekomendasi Proyek</div>',
                    unsafe_allow_html=True
                )
                st.caption("Proyek yang sesuai dengan keahlianmu.")

                proyek = [
                    ("Social Impact Tech", "95%", "Campus Food Rescue",
                     "Platform redistribusi sisa makanan layak konsumsi dari kantin kampus ke panti asuhan sekitar.",
                     "UI/UX Designer, Mobile Dev", "2/5 Terisi", "30 Okt 2024", "food"),
                    ("Edutech / Startup", "91%", "FinEdu: Literasi Finansial Gen-Z",
                     "Gamifikasi edukasi perencanaan keuangan bagi mahasiswa berbasis studi kasus.",
                     "Backend Go, Product Marketing", "3/4 Terisi", "10 Nov 2024", "finedu")
                ]

                for kategori, match, judul, deskripsi, posisi, kapasitas, batas, key in proyek:

                    st.markdown(f"""
                    <div class="dashboard-card">
                        <div style="display:flex;justify-content:space-between;">
                            <span class="dashboard-tag">{kategori}</span>
                            <span class="dashboard-match">{match} Match</span>
                        </div>
                        <h3 style="color:#172554;font-size:16px;margin-top:12px;">
                            {judul}
                        </h3>
                        <p>{deskripsi}</p>
                        <p><b>Posisi dicari:</b> {posisi}</p>
                        <p><b>Kapasitas tim:</b> {kapasitas}</p>
                        <p><b>Batas pendaftaran:</b> {batas}</p>
                    </div>
                    """, unsafe_allow_html=True)

                    if st.button("Lihat Rincian & Kriteria",
                                 key=f"detail_{key}",
                                 use_container_width=True):
                        st.info("Detail proyek akan dibuat.")

                # TENGGAT WAKTU
                st.markdown(
                    '<div class="dashboard-section-title">⏰ Tenggat Waktu Terdekat</div>',
                    unsafe_allow_html=True
                )

                st.markdown("""
                <div class="dashboard-card">
                    <h3 style="font-size:14px;color:#172554;">
                        🔴 Final UI Review EcoTrack
                    </h3>
                    <p>Internal Team Sprint Retrospective</p>
                    <p><b>22 November</b> • Besok</p>
                    <hr>
                    <h3 style="font-size:14px;color:#172554;">
                        📄 Submit Proposal PKM-KC
                    </h3>
                    <p>Pengunggahan ke Simbelmawa Tahap 1</p>
                    <p><b>15 Desember</b> • 4 hari lagi</p>
                </div>
                """, unsafe_allow_html=True)

                # PERMINTAAN KONEKSI
                st.markdown(
                    '<div class="dashboard-section-title">🤝 Permintaan Koneksi</div>',
                    unsafe_allow_html=True
                )

                st.markdown("""
                <div class="dashboard-card">
                    <h3 style="font-size:15px;color:#172554;">
                        Rizky Maulana
                    </h3>
                    <p>Teknik Elektro • Smt 5</p>
                    <p>Tertarik kolaborasi proyek IoT & PKM.</p>
                </div>
                """, unsafe_allow_html=True)

                accept, later = st.columns(2)

                with accept:
                    if st.button("Terima", key="terima_rizky",
                                 use_container_width=True):
                        st.info("Fitur koneksi akan dibuat.")

                with later:
                    if st.button("Nanti", key="nanti_rizky",
                                 use_container_width=True):
                        st.info("Permintaan ditunda.")


# ---------- ROUTING ----------
if st.session_state.page == "landing":
    landing()

elif st.session_state.page in ("login", "register"):
    auth_page(st.session_state.page)

elif st.session_state.page == "dashboard":
    dashboard_page()
