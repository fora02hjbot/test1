import streamlit as st
import folium
from streamlit.components.v1 import html
import random

# 페이지 설정
st.set_page_config(
    page_title="강대생을 위한 감성 지도",
    page_icon="🍽️",
    layout="wide"
)

# 스타일 설정
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #fff5f5 0%, #f0f8ff 50%, #fff8f0 100%);
    }
    .main-title {
        text-align: center;
        color: #4a5568;
        font-size: 2.5rem;
        font-weight: bold;
        margin-bottom: 1rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    .subtitle {
        text-align: center;
        color: #718096;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    </style>
""", unsafe_allow_html=True)

# 앱 시작 시 풍선 효과
if 'balloons_shown' not in st.session_state:
    st.balloons()
    st.session_state.balloons_shown = True

# 제목
st.markdown('<h1 class="main-title">🍽️ 강대생을 위한 감성 지도 🗺️</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">강원대학교 춘천캠퍼스 주변 인스타 감성 맛집</p>', unsafe_allow_html=True)

# 맛집 데이터 (강원대 춘천캠퍼스 주변 위치)
restaurants = {
    "궁금": {
        "lat": 37.8720,
        "lon": 127.7480,
        "menu": "크림파스타, 로제파스타, 감바스",
        "description": "감성 넘치는 파스타 전문점"
    },
    "별당막국수": {
        "lat": 37.8700,
        "lon": 127.7500,
        "menu": "막국수, 비빔막국수, 물막국수",
        "description": "전통 막국수의 현대적 재해석"
    },
    "툭툭": {
        "lat": 37.8740,
        "lon": 127.7520,
        "menu": "툭툭볶음밥, 해물파스타, 크림리조또",
        "description": "트렌디한 한식 퓨전 레스토랑"
    },
    "어트랙티브": {
        "lat": 37.8680,
        "lon": 127.7460,
        "menu": "스테이크, 파스타, 샐러드",
        "description": "모던한 분위기의 양식당"
    },
    "후도": {
        "lat": 37.8760,
        "lon": 127.7540,
        "menu": "돈까스, 우동, 카레라이스",
        "description": "일본식 정식 전문점"
    }
}

# 사이드바
with st.sidebar:
    st.header("🎲 오늘의 추천 메뉴")
    
    if st.button("✨ 추천 받기!", type="primary", use_container_width=True):
        # 랜덤으로 맛집과 메뉴 선택
        restaurant_name = random.choice(list(restaurants.keys()))
        restaurant = restaurants[restaurant_name]
        menu_list = restaurant["menu"].split(", ")
        recommended_menu = random.choice(menu_list)
        
        st.success(f"🎉 오늘의 추천!")
        st.markdown(f"### 🏪 {restaurant_name}")
        st.markdown(f"### 🍽️ {recommended_menu}")
        st.info(f"💡 {restaurant['description']}")
        
        # 추천 결과를 세션에 저장
        st.session_state.recommended_restaurant = restaurant_name
        st.session_state.recommended_menu = recommended_menu
    
    st.markdown("---")
    st.markdown("### 📍 맛집 목록")
    for name in restaurants.keys():
        st.markdown(f"- {name}")

# 지도 생성 (강원대 춘천캠퍼스 중심)
gangwon_univ_lat = 37.8710
gangwon_univ_lon = 127.7500

m = folium.Map(
    location=[gangwon_univ_lat, gangwon_univ_lon],
    zoom_start=14,
    tiles='OpenStreetMap'
)

# 강원대학교 마커 추가
folium.Marker(
    [gangwon_univ_lat, gangwon_univ_lon],
    popup=folium.Popup(
        "<b>강원대학교 춘천캠퍼스</b>",
        max_width=200
    ),
    tooltip="강원대학교 춘천캠퍼스",
    icon=folium.Icon(color='blue', icon='university', prefix='fa')
).add_to(m)

# 각 맛집에 마커 추가
for name, info in restaurants.items():
    # 팝업 내용 생성
    popup_html = f"""
    <div style="font-family: Arial; width: 200px;">
        <h3 style="color: #2d3748; margin-bottom: 10px;">🍽️ {name}</h3>
        <p style="color: #4a5568; margin: 5px 0;"><b>대표 메뉴:</b></p>
        <p style="color: #718096; margin: 5px 0;">{info['menu']}</p>
        <p style="color: #a0aec0; font-size: 0.9em; margin-top: 10px;">{info['description']}</p>
    </div>
    """
    
    folium.Marker(
        [info['lat'], info['lon']],
        popup=folium.Popup(popup_html, max_width=250),
        tooltip=name,
        icon=folium.Icon(color='red', icon='cutlery', prefix='fa')
    ).add_to(m)

# 지도를 HTML로 변환하여 표시
map_html = m.get_root().render()
html(map_html, height=600, scrolling=True)

# 하단 정보
st.markdown("---")
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("### 📍 지도 사용법")
    st.markdown("마커를 클릭하면 맛집 정보를 확인할 수 있어요!")
with col2:
    st.markdown("### 🎲 추천 기능")
    st.markdown("사이드바에서 오늘의 추천 메뉴를 받아보세요!")
with col3:
    st.markdown("### 💡 팁")
    st.markdown("지도를 드래그하거나 확대/축소할 수 있어요!")





