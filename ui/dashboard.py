import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="게임 리뷰 분석 대시보드", page_icon="🎮", layout="wide")

API_URL = os.getenv("API_URL", "http://localhost:8000")

st.title("🎮 게임 리뷰 분석 대시보드")

# --- 사이드바 (Session 43 필수: 필터링) ---
with st.sidebar:
    st.header("🔍 리뷰 필터 설정")
    
    # 게임 목록 가져오기
    try:
        games_res = requests.get(f"{API_URL}/stats/games").json()
        game_list = ["전체"] + [g["game"] for g in games_res] if games_res else ["전체"]
    except:
        game_list = ["전체"]
    
    selected_game = st.selectbox("🎮 게임 선택", game_list)
    selected_sentiment = st.radio("🎭 감성 필터", ["전체", "긍정", "부정", "중립"])
    limit_count = st.slider("🔢 표시할 리뷰 수 제한", min_value=5, max_value=50, value=20, step=5)
    
    st.divider()
    st.markdown("### 새로운 리뷰 분석")
    review_input = st.text_area("새로운 리뷰 입력:", height=100)
    if st.button("🔍 분석하기", type="primary", use_container_width=True):
        if review_input.strip():
            with st.spinner("분석 중..."):
                try:
                    res = requests.post(f"{API_URL}/analyze", json={"review_text": review_input, "source": "manual"})
                    if res.status_code == 200:
                        st.success("✅ 분석이 완료되어 데이터베이스에 추가되었습니다. 화면을 새로고침합니다.")
                        st.rerun()
                    else:
                        st.error("서버 오류가 발생했습니다.")
                except Exception as e:
                    st.error("API 서버에 연결할 수 없습니다.")

    st.divider()
    st.markdown("### 대량 리뷰 업로드 (CSV)")
    st.info("CSV 파일을 업로드하면 최대 30개의 리뷰를 자동 분석하여 DB에 저장합니다.")
    uploaded_file = st.file_uploader("CSV 파일 선택", type=["csv"])
    if uploaded_file is not None:
        if st.button("파일 분석 시작", type="primary", use_container_width=True):
            with st.spinner("AI가 리뷰를 분석 중입니다... (1~2분 소요)"):
                try:
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "text/csv")}
                    res = requests.post(f"{API_URL}/api/upload-csv", files=files)
                    
                    if res.status_code == 200:
                        data = res.json()
                        st.success(f"✅ {data.get('message', '업로드 완료')}")
                        st.rerun()
                    else:
                        st.error(f"오류: {res.text}")
                except Exception as e:
                    st.error("API 서버에 연결할 수 없습니다.")

tab1, tab2, tab3 = st.tabs(["📊 대시보드", "🔬 검증 (Day 4)", "🎮 게임별 분석"])

with tab1:
    st.markdown("### 📊 데이터 요약 및 분석 결과")
    
    # 리뷰 데이터 불러오기 및 필터링 적용
    df_reviews = pd.DataFrame()
    try:
        reviews_res = requests.get(f"{API_URL}/reviews/detailed").json()
        if reviews_res:
            df_reviews = pd.DataFrame(reviews_res)
            
            # source에서 게임명 추출 ('demo:발로란트:...')
            def extract_game(source):
                if source and source.startswith("demo:"):
                    parts = source.split(":")
                    if len(parts) >= 2:
                        return parts[1]
                return "기타"
                
            df_reviews["game"] = df_reviews["source"].apply(extract_game)
            
            # 필터 적용
            if selected_game != "전체":
                df_reviews = df_reviews[df_reviews["game"] == selected_game]
            if selected_sentiment != "전체":
                df_reviews = df_reviews[df_reviews["sentiment"] == selected_sentiment]
                
    except Exception as e:
        st.warning("리뷰 데이터를 불러올 수 없습니다. 서버 실행을 확인하세요.")

    # 1. 통계 카드 4개 (Session 43 필수: 총 리뷰수, 긍정, 부정, 중립)
    st_col1, st_col2, st_col3, st_col4 = st.columns(4)
    if not df_reviews.empty:
        total_filtered = len(df_reviews)
        pos_count = len(df_reviews[df_reviews["sentiment"] == "긍정"])
        neg_count = len(df_reviews[df_reviews["sentiment"] == "부정"])
        neu_count = len(df_reviews[df_reviews["sentiment"] == "중립"])
    else:
        total_filtered = pos_count = neg_count = neu_count = 0
        
    st_col1.metric("📝 필터링된 총 리뷰 수", f"{total_filtered}개")
    st_col2.metric("😊 긍정 리뷰", f"{pos_count}개")
    st_col3.metric("😡 부정 리뷰", f"{neg_count}개")
    st_col4.metric("😐 중립 리뷰", f"{neu_count}개")
    
    st.divider()

    # 2. 차트 2개 나란히 배치 (Session 43 필수: 원형 차트, 막대 차트)
    c1, c2 = st.columns(2)
    with c1:
        if not df_reviews.empty and total_filtered > 0:
            df_sent = pd.DataFrame({
                "감성": ["긍정", "부정", "중립"],
                "수량": [pos_count, neg_count, neu_count]
            })
            df_sent = df_sent[df_sent["수량"] > 0]
            fig_pie = px.pie(df_sent, names="감성", values="수량", title="필터링된 감성 비율 (원형 차트)", hole=0.4,
                             color="감성", color_discrete_map={"긍정":"#4CAF50", "부정":"#F44336", "중립":"#9E9E9E"})
            st.plotly_chart(fig_pie, use_container_width=True)
        else:
            st.info("차트를 표시할 데이터가 없습니다.")

    with c2:
        if not df_reviews.empty and total_filtered > 0:
            fig_bar = px.bar(df_sent, x="감성", y="수량", color="감성", title="감성별 수량 (막대 차트)",
                             color_discrete_map={"긍정":"#4CAF50", "부정":"#F44336", "중립":"#9E9E9E"})
            st.plotly_chart(fig_bar, use_container_width=True)

    # 3. 데이터 리스트 테이블 (Session 43 필수)
    st.markdown("### 📋 상세 리뷰 목록")
    if not df_reviews.empty:
        # 개수 제한 적용
        df_display = df_reviews.head(limit_count).copy()
        
        # 보기 좋게 컬럼 정리
        df_display = df_display[["game", "review_text", "sentiment", "confidence", "keywords", "summary"]]
        df_display.columns = ["게임명", "리뷰 원문", "감성", "신뢰도", "키워드", "AI 요약"]
        
        # 신뢰도 퍼센트 포맷팅
        df_display["신뢰도"] = df_display["신뢰도"].apply(lambda x: f"{x:.1%}")
        
        st.dataframe(df_display, use_container_width=True, hide_index=True)
    else:
        st.info("조건에 맞는 리뷰가 없습니다.")

with tab2:
    st.markdown("### 💡 Day 4 핵심: 신뢰도 ≠ 정확도")
    st.info("AI가 '확신'한다고 해서 무조건 정답은 아닙니다. 장단점이 혼재된 '모호한 리뷰'에서 주로 신뢰도가 낮게 나옵니다.")
    
    try:
        dist_res = requests.get(f"{API_URL}/stats/confidence-distribution").json()
        dist = dist_res.get("distribution", {})
        total_low = dist_res.get("total_low_confidence", 0)
        
        if total_low > 0:
            st.error(f"⚠️ 주의가 필요한 낮은 신뢰도(<75%) 리뷰가 **{total_low}개** 발견되었습니다. 수동 검증이 필요합니다.")
        else:
            st.success("✅ 현재 모든 리뷰의 분석 신뢰도가 안정적입니다.")
        
        df_dist = pd.DataFrame({
            "신뢰도 구간": ["높음 (85% 이상)", "중간 (70~84%)", "낮음 (55~69%)", "매우 낮음 (55% 미만)"],
            "리뷰 수": [dist.get("high", 0), dist.get("medium", 0), dist.get("low", 0), dist.get("very_low", 0)]
        })
        
        fig = px.bar(df_dist, x="신뢰도 구간", y="리뷰 수", color="신뢰도 구간", title="신뢰도 분포 히스토그램",
                     color_discrete_sequence=["#2196F3", "#FFC107", "#FF9800", "#F44336"])
        st.plotly_chart(fig, use_container_width=True)
    except:
        st.warning("분포 데이터를 불러올 수 없습니다.")

with tab3:
    st.markdown("### 🎯 게임별 전체 분석 비교")
    try:
        games_res = requests.get(f"{API_URL}/stats/games").json()
        if games_res:
            df_games_all = pd.DataFrame(games_res)
            
            fig_games = px.bar(df_games_all, x="game", y="total_reviews", title="게임별 수집된 리뷰 수", color="game")
            st.plotly_chart(fig_games, use_container_width=True)
            
            fig_conf = px.line(df_games_all, x="game", y="average_confidence", title="게임별 평균 신뢰도 (높을수록 분석이 확실함)", markers=True)
            fig_conf.update_yaxes(range=[0, 1])
            st.plotly_chart(fig_conf, use_container_width=True)
        else:
            st.info("게임별 데이터가 아직 없습니다. 데모 데이터를 로드해보세요.")
    except:
        st.warning("게임 통계를 불러올 수 없습니다.")
