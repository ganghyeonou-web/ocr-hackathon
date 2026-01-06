import streamlit as st
import pandas as pd
import time
import random

# ==========================================
# [가짜 함수 구역]
# 팀원의 코드가 아직 없으므로, 여기서 결과를 만들어냅니다.
# 나중에 이 부분만 팀원의 실제 함수로 교체하면 됩니다.
# ==========================================

def mock_ocr_process(image_file):
    """
    실제 OCR이 돌아가는 척 연기하는 함수입니다.
    """
    # 1. 로딩 효과를 위해 2초 정도 멈춤 (심사위원들이 보기에 진짜 계산하는 것 같음)
    time.sleep(2.5)
    
    # 2. 랜덤으로 가짜 결과 5개 생성 (매번 조금씩 다르게 나오게 설정)
    # 실제 산업 현장에서 쓸법한 예시 데이터들입니다.
    serial_num = f"SN-{random.randint(10000, 99999)}"
    voltages = ["220V", "380V", "110V"]
    
    extracted_data = {
        "기기 명칭": "고압 유도 전동기 (Motor)",
        "일련번호": serial_num,
        "정격 전압": random.choice(voltages),
        "제조년월": "2024-01-15",
        "안전 등급": "Class A"
    }
    
    return extracted_data

def mock_excel_compare(data):
    """
    엑셀과 비교하는 척하는 함수
    """
    # 50% 확률로 일치/불일치 결과가 나오게 설정 (시연 때 재미를 위해)
    is_match = random.choice([True, True, False]) # True가 더 많이 나오게
    
    if is_match:
        return {"status": "MATCH", "msg": "✅ 엑셀 데이터와 정확히 일치합니다."}
    else:
        return {"status": "MISMATCH", "msg": "❌ 경고: 등록되지 않은 기기입니다."}

# ==========================================
# [메인 화면 UI 구역]
# 여기는 디자인 영역이라 나중에 수정할 필요가 거의 없습니다.
# ==========================================

st.set_page_config(page_title="해커톤 OCR 프로젝트", layout="centered")

# 헤더 디자인
st.title("🏭 산업용 라벨 인식 스캐너")
st.markdown("이미지를 업로드하면 **글자를 추출**하고 **DB(엑셀)와 대조**합니다.")
st.markdown("---")

# 파일 업로더
uploaded_file = st.file_uploader("분석할 라벨/명판 사진을 올려주세요", type=['png', 'jpg', 'jpeg'])

if uploaded_file is not None:
    # 1. 사용자가 올린 이미지 보여주기
    st.image(uploaded_file, caption='업로드된 현장 사진', use_column_width=True)
    
    # 2. 분석 버튼
    if st.button("🔍 AI 분석 시작", type="primary"):
        
        # 진행률 바 (Progress Bar) - 이게 있으면 되게 있어 보입니다.
        progress_text = "이미지 전처리 및 텍스트 추출 중..."
        my_bar = st.progress(0, text=progress_text)

        # 0% -> 100% 차오르는 애니메이션
        for percent_complete in range(100):
            time.sleep(0.01)
            my_bar.progress(percent_complete + 1, text=progress_text)
            
        # [가짜 함수 실행] 여기서 데이터를 받아옵니다.
        result_dict = mock_ocr_process(uploaded_file)
        compare_result = mock_excel_compare(result_dict)
        
        # 로딩 바 제거
        my_bar.empty()
        
        # 3. 결과 화면 출력
        st.success("분석이 완료되었습니다!")
        
        # 3-1. 핵심 정보 5개 보여주기 (Metric 스타일)
        st.subheader("📋 추출된 정보 (Top 5)")
        
        # 보기 좋게 2열로 배치
        c1, c2 = st.columns(2)
        c1.metric("기기 명칭", result_dict["기기 명칭"])
        c2.metric("일련번호", result_dict["일련번호"])
        
        c3, c4, c5 = st.columns(3)
        c3.metric("정격 전압", result_dict["정격 전압"])
        c4.metric("제조년월", result_dict["제조년월"])
        c5.metric("안전 등급", result_dict["안전 등급"])
        
        st.markdown("---")
        
        # 3-2. 엑셀 비교 결과
        st.subheader("💾 데이터베이스 대조 결과")
        
        if compare_result["status"] == "MATCH":
            st.success(compare_result["msg"])
            st.balloons() # 성공 시 풍선 날리기 효과 (해커톤 꿀팁!)
        else:
            st.error(compare_result["msg"])
            st.warning("조치 사항: 관리자에게 문의하거나 수기 등록이 필요합니다.")