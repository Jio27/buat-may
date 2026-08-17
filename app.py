import streamlit as st

# =========================
# SETTING HALAMAN
# =========================

st.set_page_config(
    page_title="Mayla Sayangku 💗",
    page_icon="💗",
    layout="centered"
)

# =========================
# CSS PINK AESTHETIC
# =========================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #ffd6e7 0%,
        #ffe6f0 50%,
        #fff0f6 100%
    );
}

.main {
    max-width: 700px;
}

h1, h2, h3 {
    color: #d63384 !important;
    text-align: center;
    font-family: "Trebuchet MS", sans-serif;
}

p, label {
    color: #8f2457 !important;
    font-family: "Trebuchet MS", sans-serif;
}

/* Kotak input */
.stTextInput input {
    border-radius: 15px;
    border: 2px solid #ff9fc5;
    background-color: #fff7fa;
    color: #8f2457;
    padding: 12px;
}

/* Semua tombol */
.stButton > button {
    width: 100%;
    border-radius: 18px;
    border: none;
    background: linear-gradient(
        135deg,
        #ff69a4,
        #ff8fba
    );
    color: white;
    font-size: 18px;
    font-weight: bold;
    padding: 12px;
    box-shadow: 0px 5px 15px rgba(255, 105, 164, 0.3);
    transition: 0.2s;
}

.stButton > button:hover {
    transform: scale(1.03);
    background: linear-gradient(
        135deg,
        #ff4f94,
        #ff78ad
    );
}

/* Kotak success */
div[data-testid="stAlert"] {
    border-radius: 18px;
}

/* Love terbang */
.love {
    position: fixed;
    bottom: -50px;
    font-size: 30px;
    animation: naik 6s linear infinite;
    opacity: 0.8;
}

@keyframes naik {
    0% {
        transform: translateY(0);
        opacity: 0;
    }

    20% {
        opacity: 1;
    }

    100% {
        transform: translateY(-110vh);
        opacity: 0;
    }
}

</style>
""", unsafe_allow_html=True)


# =========================
# SESSION STATE
# =========================

if "page" not in st.session_state:
    st.session_state.page = "nama"


# =========================
# HALAMAN PENYUSUP
# =========================

if st.session_state.page == "penyusup":

    st.title("🚨 TETOTTT PENYUSUPPP 🚨")

    st.write("")
    st.header("KAMU SIAPA?! 😭")
    st.write(
        "Nama yang kamu masukkan tidak terdaftar sebagai Mayla 😤"
    )

    st.write("🚨 🚨 🚨 🚨 🚨")

    if st.button("⬅️ Kembali"):
        st.session_state.page = "nama"
        st.rerun()


# =========================
# HALAMAN NAMA
# =========================

elif st.session_state.page == "nama":

    st.title("💗 Mayla Sayangku 💗")

    st.write("")
    st.subheader("Nama panjang kamu siapa yh? 👀")

    nama = st.text_input(
        "Masukkan nama kamu:",
        placeholder="Tulis nama lengkap di sini..."
    )

    if st.button("Masuk 💕"):

        if nama.strip().lower() == "ni kadek mayla dwi aryanti":
            st.session_state.page = "pacar"
            st.rerun()

        else:
            st.session_state.page = "penyusup"
            st.rerun()


# =========================
# HALAMAN NAMA PACAR
# =========================

elif st.session_state.page == "pacar":

    st.title("💗 Verifikasi Kedua 💗")

    st.write("")
    st.subheader(
        "Siapa nama pacarmu? (panggilan) 👀"
    )

    pacar = st.text_input(
        "Jawab di sini:",
        placeholder="Nama panggilan..."
    )

    if st.button("Jawab ❤️"):

        # HARUS PERSIS "Jio"
        if pacar == "Jio":
            st.session_state.page = "sayang"
            st.rerun()

        else:
            st.session_state.page = "penyusup"
            st.rerun()


# =========================
# HALAMAN PERTANYAAN
# =========================

elif st.session_state.page == "sayang":

    st.title("💗 Pertanyaan Terakhir 💗")

    st.write("")
    st.header("Mayla sayang Jio tidak? 🥺")

    st.write("")

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "💕 SAYANG",
            use_container_width=True
        ):
            st.session_state.page = "love"
            st.rerun()

    with col2:

        if st.button(
            "😭 TIDAK",
            use_container_width=True
        ):
            st.session_state.page = "sedih"
            st.rerun()


# =========================
# HALAMAN LOVE
# =========================

elif st.session_state.page == "love":

    st.title("💗💗💗")

    st.header(
        "SEMANGAAATTT YAAA NUGASNYAAAAA!!!! 😭🔥"
    )

    st.write("")

    st.success(
        "AKU SAYANGGG KAMU JUGAAA!!! 🥰❤️"
    )

    st.write("")

    st.markdown(
        """
        <div class="love" style="left:10%;">💗</div>
        <div class="love" style="left:25%; animation-delay:1s;">💕</div>
        <div class="love" style="left:40%; animation-delay:2s;">❤️</div>
        <div class="love" style="left:55%; animation-delay:0.5s;">💖</div>
        <div class="love" style="left:70%; animation-delay:1.5s;">💗</div>
        <div class="love" style="left:85%; animation-delay:3s;">💕</div>
        """,
        unsafe_allow_html=True
    )

    st.balloons()


# =========================
# HALAMAN TIDAK
# =========================

elif st.session_state.page == "sedih":

    st.title("😭💔")

    st.header(
        "HUWAAAAAAAaaAAAAAaaaaa :c"
    )

    st.write("")
    st.write("💔 💔 💔 💔 💔")

    st.write(
        "Jio sedihhhhh 😭"
    )

    st.write("")

    if st.button("🥺 Coba lagi"):

        st.session_state.page = "sayang"
        st.rerun()
