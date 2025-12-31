# GitHub 업로드 및 Streamlit Cloud 배포 가이드

## 📋 사전 준비

1. GitHub 계정이 있어야 합니다 (없으면 [github.com](https://github.com)에서 가입)
2. Git이 설치되어 있어야 합니다 (없으면 [git-scm.com](https://git-scm.com)에서 다운로드)

## 🚀 GitHub에 코드 업로드하기

### 1단계: Git 저장소 초기화

터미널(또는 PowerShell)을 열고 프로젝트 폴더로 이동한 후:

```bash
# 현재 디렉토리 확인
cd C:\Users\사용자\Desktop\test1

# Git 저장소 초기화
git init
```

### 2단계: 파일 추가 및 커밋

```bash
# 모든 파일을 스테이징 영역에 추가
git add .

# 첫 번째 커밋 생성
git commit -m "Initial commit: 통신사 고객 이탈 예측 시스템"
```

### 3단계: GitHub에서 새 저장소 생성

1. [GitHub.com](https://github.com)에 로그인
2. 우측 상단의 **"+"** 버튼 클릭 → **"New repository"** 선택
3. 저장소 이름 입력 (예: `telco-churn-prediction`)
4. **Public** 또는 **Private** 선택
5. **"Create repository"** 클릭
   - ⚠️ **중요**: "Initialize this repository with a README" 체크하지 마세요!

### 4단계: 원격 저장소 연결 및 푸시

GitHub에서 생성한 저장소의 URL을 복사한 후 (예: `https://github.com/your-username/telco-churn-prediction.git`):

```bash
# 원격 저장소 추가 (your-username과 저장소 이름을 실제 값으로 변경)
git remote add origin https://github.com/your-username/telco-churn-prediction.git

# 기본 브랜치 이름을 main으로 설정
git branch -M main

# GitHub에 코드 업로드
git push -u origin main
```

**첫 번째 푸시 시 GitHub 로그인 창이 뜰 수 있습니다.**

## 🌐 Streamlit Cloud 배포하기

### 1단계: Streamlit Cloud 접속

1. [share.streamlit.io](https://share.streamlit.io) 접속
2. GitHub 계정으로 로그인

### 2단계: 새 앱 배포

1. **"New app"** 버튼 클릭
2. 다음 정보 입력:
   - **Repository**: 방금 만든 GitHub 저장소 선택
   - **Branch**: `main` (또는 `master`)
   - **Main file path**: `app.py`
3. **"Deploy!"** 버튼 클릭

### 3단계: 배포 완료 대기

- 배포가 완료되면 자동으로 URL이 생성됩니다
- 예: `https://your-app-name.streamlit.app`

## ⚠️ 주의사항

### 모델 파일 업로드

`churn_model.pkl` 파일이 크거나 민감한 정보가 포함되어 있다면:

1. **옵션 1**: `.gitignore`에서 `*.pkl` 주석 해제하여 업로드하지 않기
   - 대신 Streamlit Cloud에서 모델을 다시 학습하거나
   - 다른 저장소(Git LFS, Google Drive 등)에 저장

2. **옵션 2**: 파일을 업로드하기
   - `churn_model.pkl` 파일이 GitHub에 있어야 앱이 작동합니다
   - 현재 `.gitignore`에는 `*.pkl`이 주석 처리되어 있어 업로드됩니다

### 데이터 파일

`Telco Customer Churn.csv` 파일도 필요하다면:
- 현재 `.gitignore`에는 `*.csv`가 주석 처리되어 있어 업로드됩니다
- 파일이 크면 Git LFS 사용 고려

## 🔄 업데이트 방법

코드를 수정한 후 GitHub에 업로드:

```bash
# 변경사항 확인
git status

# 변경된 파일 추가
git add .

# 커밋 생성
git commit -m "업데이트 내용 설명"

# GitHub에 푸시
git push
```

Streamlit Cloud는 자동으로 변경사항을 감지하고 재배포합니다.

## 📝 체크리스트

배포 전 확인사항:

- [ ] `requirements.txt` 파일이 있고 모든 패키지가 포함되어 있는가?
- [ ] `churn_model.pkl` 파일이 있는가? (또는 모델을 생성하는 코드가 있는가?)
- [ ] `app.py` 파일이 올바른 경로에 있는가?
- [ ] `.gitignore` 파일이 적절히 설정되어 있는가?
- [ ] 모든 파일이 GitHub에 업로드되었는가?

## 🆘 문제 해결

### Git 푸시 오류
```bash
# 원격 저장소 URL 확인
git remote -v

# 원격 저장소 URL 변경
git remote set-url origin https://github.com/your-username/repo-name.git
```

### Streamlit Cloud 배포 실패
- `requirements.txt`에 모든 패키지가 포함되어 있는지 확인
- 로그를 확인하여 오류 메시지 확인
- 모델 파일 경로가 올바른지 확인

## 📚 추가 자료

- [Git 공식 문서](https://git-scm.com/doc)
- [GitHub 가이드](https://guides.github.com)
- [Streamlit Cloud 문서](https://docs.streamlit.io/streamlit-community-cloud)


