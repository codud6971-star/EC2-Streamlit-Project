import streamlit as st
import time

# 앱 화면 구성
st.title("🚀 EC2 배포 실습 앱")
st.header("정보융합학부 과제 제출용")

st.write("이 페이지가 보인다면 AWS EC2 환경에서 배포가 성공한 것입니다.")

# 입력창과 버튼
user_name = st.text_input("사용자 이름을 입력해 주세요:")

if st.button("서버에 로그 남기기"):
    st.balloons()
    st.success(f"{user_name}님, 접속을 환영합니다!")
    
    # 이 부분의 결과가 EC2 터미널에 실시간으로 출력됩니다 (과제 필수 사항)
    print(f"[ACTION] {time.strftime('%H:%M:%S')} - '{user_name}' 사용자가 버튼을 클릭했습니다.")




