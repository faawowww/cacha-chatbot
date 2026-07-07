import streamlit as st
from hybrid_search import hybrid_search

# ==================================
# PAGE CONFIG
# ==================================
st.set_page_config(
    page_title="Cacha · Konsultasi Fikih",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==================================
# CUSTOM CSS — tema Cacha
# ==================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=DM+Sans:wght@300;400;500&display=swap');

/* Reset warna dasar Streamlit */
html, body, [class*="css"], .stApp {
    background-color: #fdf8f5 !important;
    font-family: 'DM Sans', system-ui, sans-serif !important;
    color: #3d1a22 !important;
}

/* Sembunyikan elemen bawaan Streamlit yang tidak perlu */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 20px 28px 40px !important; max-width: 100% !important; }

/* ===== HEADER CACHA ===== */
.cacha-header {
    background: #6B2D3E;
    border-radius: 16px;
    padding: 20px 24px;
    margin-bottom: 20px;
    display: flex;
    align-items: center;
    gap: 14px;
}
.cacha-header-logo {
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-size: 22px;
    font-weight: 600;
    color: #EDD8DC;
}
.cacha-header-sub {
    font-size: 12px;
    color: rgba(237,216,220,0.6);
    margin-top: 2px;
}
.cacha-sync-badge {
    margin-left: auto;
    background: rgba(237,216,220,0.12);
    color: #EDD8DC;
    padding: 5px 14px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 500;
}

/* ===== PESAN SELAMAT DATANG ===== */
.welcome-bubble {
    background: #ffffff;
    border: 1px solid #e8d5cc;
    border-radius: 16px;
    border-bottom-left-radius: 4px;
    padding: 16px 20px;
    margin-bottom: 20px;
    font-size: 14px;
    color: #3d1a22;
    line-height: 1.7;
    max-width: 75%;
    box-shadow: 0 1px 3px rgba(107,45,62,0.08);
}
.welcome-bubble .ai-name {
    font-size: 12px;
    font-weight: 500;
    color: #6B2D3E;
    margin-bottom: 6px;
}

/* ===== KARTU HASIL ===== */
.result-card {
    background: #ffffff;
    border: 1px solid #e8d5cc;
    border-radius: 16px;
    border-bottom-left-radius: 4px;
    padding: 20px 22px;
    margin-bottom: 14px;
    box-shadow: 0 1px 3px rgba(107,45,62,0.08);
}
.result-num-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: #EDD8DC;
    color: #6B2D3E;
    padding: 4px 12px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 500;
    margin-bottom: 12px;
}
.result-question {
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-size: 17px;
    font-weight: 600;
    color: #3d1a22;
    margin-bottom: 14px;
    line-height: 1.4;
    font-style: italic;
}
.answer-box {
    background: #fdf8f5;
    border-left: 3px solid #6B2D3E;
    padding: 14px 16px;
    border-radius: 0 10px 10px 0;
    margin-bottom: 12px;
    font-size: 13px;
    color: #3d1a22;
    line-height: 1.75;
}
.answer-box .answer-label {
    font-size: 10px;
    font-weight: 500;
    color: #6B2D3E;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    margin-bottom: 8px;
}
.ref-box {
    background: #fdf0f3;
    border-left: 3px solid #D8A7B1;
    padding: 12px 16px;
    border-radius: 0 10px 10px 0;
    font-size: 12px;
    color: #7a6a65;
    line-height: 1.65;
}
.ref-box .ref-label {
    font-size: 10px;
    font-weight: 500;
    color: #9e4458;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    margin-bottom: 6px;
}
.score-row {
    display: flex;
    gap: 10px;
    margin-top: 12px;
}
.score-pill {
    font-size: 10px;
    color: #a89490;
    background: #fdf8f5;
    border: 1px solid #e8d5cc;
    padding: 3px 10px;
    border-radius: 999px;
}

/* ===== NOT FOUND ===== */
.not-found-box {
    background: #fff5f5;
    border: 1px solid #fcc;
    border-radius: 12px;
    padding: 16px 20px;
    font-size: 13px;
    color: #7a6a65;
    line-height: 1.7;
}

/* ===== CHAT INPUT STYLING ===== */
.stChatInput > div {
    border-radius: 999px !important;
    border: 1.5px solid #e8d5cc !important;
    background: #ffffff !important;
}
.stChatInput > div:focus-within {
    border-color: #6B2D3E !important;
    box-shadow: 0 0 0 3px rgba(107,45,62,0.08) !important;
}
.stChatInput textarea {
    font-size: 13px !important;
    color: #3d1a22 !important;
}

/* ===== CHAT MESSAGES ===== */
[data-testid="stChatMessage"] {
    background: transparent !important;
    padding: 4px 0 !important;
}

/* ===== SPINNER ===== */
.stSpinner > div {
    border-top-color: #6B2D3E !important;
}

/* ===== SCROLLBAR ===== */
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: #e8d5cc; border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

# ==================================
# HEADER
# ==================================
st.markdown("""
<div class="cacha-header">
    <div>
        <div class="cacha-header-logo">✦ Cacha AI</div>
        <div class="cacha-header-sub">Konsultan Fikih Wanita · Madzhab Syafi'i</div>
    </div>
    <div class="cacha-sync-badge">Basis pengetahuan aktif ✓</div>
</div>
""", unsafe_allow_html=True)

# ==================================
# SESSION STATE
# ==================================
if "messages" not in st.session_state:
    st.session_state.messages = []

# ==================================
# PESAN SELAMAT DATANG (hanya sekali)
# ==================================
if not st.session_state.messages:
    st.markdown("""
<div class="welcome-bubble">
    <div class="ai-name">Cacha AI</div>
    Assalamu'alaikum 🌸 Aku Cacha, teman fikih harianmu.<br><br>
    Kamu bisa tanyakan apa saja seputar <b>haid, nifas, istihadhah, mandi wajib,</b>
    atau hukum ibadah wanita lainnya. Aku akan menjawab berdasarkan
    referensi kitab fikih Madzhab Syafi'i.
</div>
""", unsafe_allow_html=True)

# ==================================
# TAMPILKAN RIWAYAT CHAT
# ==================================
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"], unsafe_allow_html=True)

# ==================================
# CHAT INPUT
# ==================================
prompt = st.chat_input("Tanyakan tentang haid, nifas, atau mandi wajib…")

# ==================================
# PROSES PERTANYAAN
# ==================================
if prompt:
    # Simpan & tampilkan pesan user
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Proses jawaban
    with st.chat_message("assistant"):
        with st.spinner("Mencari dalam basis pengetahuan fikih…"):
            result = hybrid_search(prompt)

        if result["status"] == "not_found":
            html = """
<div class="not-found-box">
    Maaf, pertanyaan ini belum ada dalam basis pengetahuan fikih yang tersedia.
    Coba rumuskan ulang pertanyaanmu, atau tanyakan topik yang lebih spesifik
    seperti <em>haid, nifas, istihadhah, atau mandi wajib</em>.
</div>"""
            st.markdown(html, unsafe_allow_html=True)
            bot_response = html

        else:
            bot_response = ""
            jumlah = len(result["results"])

            # Badge jumlah hasil
            st.markdown(
                f'<p style="font-size:12px;color:#9e4458;margin-bottom:12px">'
                f'✦ Ditemukan {jumlah} jawaban paling relevan</p>',
                unsafe_allow_html=True
            )

            for i, item in enumerate(result["results"], start=1):
                sbert_pct = round(item["sbert_score"] * 100, 1)
                tfidf_pct = round(item["tfidf_score"] * 100, 1)

                html = f"""
<div class="result-card">
    <div class="result-num-badge">✦ Hasil {i} dari {jumlah}</div>
    <div class="result-question">{item['matched_question']}</div>
    <div class="answer-box">
        <div class="answer-label">Jawaban</div>
        {item['answer']}
    </div>
    <div class="ref-box">
        <div class="ref-label">Referensi Kitab</div>
        {item['reference']}
    </div>
    <div class="score-row">
        <span class="score-pill">Relevansi semantik: {sbert_pct}%</span>
        <span class="score-pill">Kecocokan kata: {tfidf_pct:.2f}</span>
    </div>
</div>"""
                st.markdown(html, unsafe_allow_html=True)
                bot_response += html

    st.session_state.messages.append({
        "role": "assistant",
        "content": bot_response
    })

# ==================================
# TOMBOL HAPUS RIWAYAT (di bawah)
# ==================================
if st.session_state.messages:
    col1, col2, col3 = st.columns([4, 1, 4])
    with col2:
        if st.button("Hapus riwayat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
