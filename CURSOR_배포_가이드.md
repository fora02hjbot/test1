# 🚀 Cursor에서 GitHub 업로드 및 배포하기

## 방법 1: Cursor 내장 Git 기능 사용 (가장 간단!)

### 1단계: GitHub에 저장소 만들기
1. [github.com](https://github.com) 로그인
2. 우측 상단 **"+"** → **"New repository"**
3. 저장소 이름 입력 (예: `churn-prediction`)
4. **"Create repository"** 클릭
   - ⚠️ "Initialize with README" 체크하지 마세요!

### 2단계: Cursor에서 Git 초기화
1. Cursor 왼쪽 사이드바에서 **소스 제어 아이콘** 클릭 (또는 `Ctrl+Shift+G`)
2. **"Initialize Repository"** 클릭
3. 모든 파일이 자동으로 스테이징됩니다

### 3단계: 첫 커밋 만들기
1. 상단에 커밋 메시지 입력창이 보입니다
2. 메시지 입력: `Initial commit`
3. **"Commit"** 버튼 클릭 (또는 `Ctrl+Enter`)

### 4단계: GitHub에 푸시
1. 소스 제어 패널에서 **"..."** (점 3개) 메뉴 클릭
2. **"Remote"** → **"Add Remote"** 선택
3. Remote name: `origin`
4. Remote URL: `https://github.com/your-username/repo-name.git` (실제 URL 입력)
5. **"Publish Branch"** 버튼 클릭 (또는 상단의 "Publish Branch" 버튼)

### 5단계: Streamlit Cloud 배포
1. [share.streamlit.io](https://share.streamlit.io) 접속
2. GitHub 로그인
3. **"New app"** 클릭
4. 설정:
   - **Repository**: 방금 만든 저장소 선택
   - **Branch**: `main`
   - **Main file path**: `app.py`
5. **"Deploy!"** 클릭

완료! 🎉

---

## 방법 2: Cursor 터미널 사용 (빠른 방법)

Cursor 하단의 터미널을 열고:

```bash
# 1. Git 초기화 및 커밋
git init
git add .
git commit -m "Initial commit"

# 2. GitHub 저장소 연결 (URL만 변경)
git remote add origin https://github.com/your-username/repo-name.git
git branch -M main
git push -u origin main
```

그 다음 Streamlit Cloud에서 배포만 하면 됩니다!

---

## 방법 3: Cursor Command Palette 사용

1. `Ctrl+Shift+P` (또는 `F1`) 눌러서 명령 팔레트 열기
2. `Git: Clone` 입력 → GitHub 저장소 URL 입력
3. 또는 `Git: Publish to GitHub` 입력 (저장소가 없으면 자동 생성)

---

## ⚡ 빠른 체크리스트

- [ ] `churn_model.pkl` 파일 확인 (없으면 analysis.ipynb 실행)
- [ ] GitHub에 저장소 생성
- [ ] Cursor에서 "Publish Branch" 클릭
- [ ] Streamlit Cloud에서 배포

---

## 💡 Cursor Git 단축키

- `Ctrl+Shift+G`: 소스 제어 패널 열기
- `Ctrl+Enter`: 커밋
- `Ctrl+Shift+P`: 명령 팔레트

---

## 🆘 문제 해결

### "Publish Branch" 버튼이 안 보여요
- 먼저 커밋을 만들어야 합니다
- 소스 제어 패널에서 파일을 스테이징하고 커밋하세요

### GitHub 인증 오류
- GitHub에서 Personal Access Token 생성 필요
- Settings → Developer settings → Personal access tokens → Generate new token
- 권한: `repo` 체크
- 토큰을 비밀번호처럼 사용

### 모델 파일이 너무 커요
- `.gitignore`에서 `*.pkl` 주석 해제하면 업로드 안 됨
- 대신 Streamlit Cloud에서 모델을 다시 학습하거나
- Git LFS 사용 고려


