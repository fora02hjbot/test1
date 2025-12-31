# 통신사 고객 이탈 예측 시스템

Random Forest 모델을 활용한 고객 이탈 예측 및 분석 프로젝트

## 📋 프로젝트 개요

이 프로젝트는 Telco Customer Churn 데이터를 활용하여:
- 고객 이탈 예측 모델 개발 (Random Forest)
- 탐색적 데이터 분석 (EDA)
- Streamlit 웹 애플리케이션을 통한 실시간 예측

## 🚀 주요 기능

### 1. 데이터 분석 (analysis.ipynb)
- 데이터 전처리 및 품질 개선
- 이탈에 가장 큰 영향을 주는 변수 식별
- 상위 3개 변수 시각화 및 분석
- Random Forest 모델 학습 및 평가

### 2. 웹 애플리케이션 (app.py)
- 고객 정보 입력 인터페이스
- 실시간 이탈 확률 예측
- 위험도별 경고 메시지 표시

## 📦 설치 방법

### 1. 저장소 클론
```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2. 가상환경 생성 및 활성화 (선택사항)
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
```

### 3. 패키지 설치
```bash
pip install -r requirements.txt
```

## 🎯 사용 방법

### 모델 학습
1. `analysis.ipynb` 노트북을 열고 모든 셀을 순서대로 실행
2. 모델이 학습되고 `churn_model.pkl` 파일이 생성됩니다

### 웹 앱 실행
```bash
streamlit run app.py
```

브라우저에서 `http://localhost:8501`로 접속하여 사용할 수 있습니다.

## 📊 모델 성능

- **정확도 (Accuracy)**: 모델 학습 후 확인
- **F1-Score**: 모델 학습 후 확인

## 🌐 Streamlit Cloud 배포

1. GitHub에 코드 업로드
2. [Streamlit Cloud](https://streamlit.io/cloud)에 접속
3. "New app" 클릭
4. GitHub 저장소 선택
5. Main file path: `app.py` 입력
6. Deploy!

## 📁 프로젝트 구조

```
.
├── analysis.ipynb          # 데이터 분석 및 모델 학습 노트북
├── app.py                  # Streamlit 웹 애플리케이션
├── churn_model.pkl        # 학습된 모델 (생성 필요)
├── Telco Customer Churn.csv  # 데이터셋
├── requirements.txt       # 필요한 패키지 목록
├── .gitignore            # Git 제외 파일 목록
└── README.md             # 프로젝트 설명서
```

## 🔧 기술 스택

- **Python**: 3.8+
- **Machine Learning**: scikit-learn (Random Forest)
- **Data Analysis**: pandas, numpy
- **Visualization**: matplotlib, seaborn
- **Web Framework**: Streamlit

## 📝 라이선스

이 프로젝트는 교육 목적으로 제작되었습니다.

## 👤 작성자

Your Name

## 🙏 감사의 말

Telco Customer Churn 데이터셋을 제공해주신 분들께 감사드립니다.


