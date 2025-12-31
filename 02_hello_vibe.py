import streamlit as st

# 파스텔톤 배경색 설정
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #ffeef8 0%, #e8f4f8 50%, #fff4e6 100%);
    }
    .main-title {
        text-align: center;
        color: #6b5b95;
        font-size: 3rem;
        font-weight: bold;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    .mood-container {
        background-color: rgba(255, 255, 255, 0.7);
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin: 2rem 0;
    }
    .encouragement-text {
        font-size: 1.5rem;
        color: #5a5a5a;
        text-align: center;
        padding: 1.5rem;
        background: linear-gradient(135deg, #ffd6e8 0%, #c8e6f5 100%);
        border-radius: 15px;
        margin-top: 1rem;
        font-weight: 500;
    }
    </style>
""", unsafe_allow_html=True)

# 제목
st.markdown('<h1 class="main-title">🎈 오늘의 기분은? 🎈</h1>', unsafe_allow_html=True)

# 기분 선택 옵션
moods = {
    "😊 행복해요": {
        "message": "오늘도 행복한 하루 보내세요! 당신의 미소가 세상을 밝게 만듭니다! ✨",
        "color": "#FFD700"
    },
    "😢 슬퍼요": {
        "message": "슬픔도 지나갈 거예요. 당신은 충분히 강하고, 곧 더 나은 날이 올 거예요! 💙",
        "color": "#87CEEB"
    },
    "😡 화나요": {
        "message": "심호흡을 깊게 해보세요. 당신의 평온함이 모든 것을 해결할 수 있어요! 🌸",
        "color": "#FFB6C1"
    },
    "😰 불안해요": {
        "message": "걱정하지 마세요. 당신은 할 수 있어요! 한 걸음씩 천천히 나아가면 돼요! 🌟",
        "color": "#DDA0DD"
    },
    "😴 피곤해요": {
        "message": "충분한 휴식이 필요해요. 자신을 돌보는 것도 중요합니다! 푹 쉬세요! 💤",
        "color": "#B0E0E6"
    },
    "😎 평온해요": {
        "message": "완벽한 상태예요! 이 평온함을 유지하며 하루를 즐기세요! 🧘",
        "color": "#98D8C8"
    },
    "🎉 신나요": {
        "message": "대단해요! 이 에너지로 멋진 하루를 만들어가세요! 화이팅! 🚀",
        "color": "#FFA07A"
    }
}

# 기분 선택 컨테이너
st.markdown('<div class="mood-container">', unsafe_allow_html=True)

selected_mood = st.radio(
    "오늘의 기분을 선택해주세요:",
    options=list(moods.keys()),
    horizontal=False
)

st.markdown('</div>', unsafe_allow_html=True)

# 버튼 클릭 시 응원 문구와 풍선 효과
if st.button("🎈 응원 받기!", type="primary", use_container_width=True):
    selected_data = moods[selected_mood]
    
    # 풍선 효과
    st.balloons()
    
    # 응원 문구 표시
    st.markdown(f'<div class="encouragement-text">{selected_data["message"]}</div>', unsafe_allow_html=True)
    
    # 추가 이모지 효과
    st.markdown("<br>", unsafe_allow_html=True)
    color = selected_data["color"]
    st.markdown(f'<h2 style="text-align: center; color: {color};">💝 당신을 응원합니다! 💝</h2>', unsafe_allow_html=True)

# 하단 안내 문구
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align: center; color: #888; font-size: 0.9rem;'>"
    "기분을 선택하고 버튼을 눌러보세요! 🎈</p>",
    unsafe_allow_html=True
)
