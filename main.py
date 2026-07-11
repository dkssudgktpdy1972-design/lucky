import streamlit as st
import random
from datetime import datetime

st.set_page_config(
    page_title="오늘의 운세",
    page_icon="🔮",
    layout="centered"
)

# -----------------------------
# 운세 데이터
# -----------------------------
fortune_list = [
    {
        "title": "🌞 최고의 하루",
        "fortune": "오늘은 새로운 도전을 시작하기 좋은 날입니다.",
        "love": "좋은 인연이 다가올 수 있습니다.",
        "money": "뜻밖의 행운이 찾아올 수 있습니다.",
        "study": "집중력이 높아져 공부가 잘 됩니다.",
        "lucky_color": "파란색",
        "lucky_number": "7"
    },
    {
        "title": "🍀 행운 가득",
        "fortune": "평소보다 운이 좋은 하루입니다.",
        "love": "주변 사람들과 즐거운 시간을 보내세요.",
        "money": "계획적인 소비가 도움이 됩니다.",
        "study": "복습하면 좋은 결과가 있습니다.",
        "lucky_color": "초록색",
        "lucky_number": "3"
    },
    {
        "title": "⭐ 차분한 하루",
        "fortune": "무리하지 않으면 좋은 결과가 있습니다.",
        "love": "배려가 좋은 관계를 만듭니다.",
        "money": "큰 지출은 미루는 것이 좋습니다.",
        "study": "기초를 다시 점검해 보세요.",
        "lucky_color": "하늘색",
        "lucky_number": "9"
    }
]

# -----------------------------
# 세션 상태
# -----------------------------
if "result" not in st.session_state:
    st.session_state.result = None

if "name" not in st.session_state:
    st.session_state.name = ""

# -----------------------------
# 제목
# -----------------------------
st.title("🔮 오늘의 운세")

today = datetime.now().strftime("%Y-%m-%d")
st.write(f"오늘 날짜 : **{today}**")

st.markdown("---")

name = st.text_input("이름을 입력하세요", key="name")

col1, col2 = st.columns(2)

with col1:
    if st.button("✨ 운세 보기", use_container_width=True):
        if st.session_state.name.strip() == "":
            st.warning("이름을 입력해주세요.")
        else:
            random.seed(st.session_state.name + today)
            st.session_state.result = random.choice(fortune_list)

with col2:
    if st.button("🔄 운세 초기화", use_container_width=True):
        st.session_state.result = None
        st.session_state.name = ""
        st.rerun()

# -----------------------------
# 결과 출력
# -----------------------------
if st.session_state.result:

    result = st.session_state.result

    st.success(f"{st.session_state.name}님의 오늘의 운세")

    st.subheader(result["title"])

    st.write("### 🌟 종합 운세")
    st.write(result["fortune"])

    st.write("### ❤️ 연애운")
    st.write(result["love"])

    st.write("### 💰 금전운")
    st.write(result["money"])

    st.write("### 📚 학업운")
    st.write(result["study"])

    c1, c2 = st.columns(2)

    with c1:
        st.metric("행운의 숫자", result["lucky_number"])

    with c2:
        st.metric("행운의 색", result["lucky_color"])

st.markdown("---")
st.caption("오늘의 운세는 재미를 위한 콘텐츠입니다 😊")
