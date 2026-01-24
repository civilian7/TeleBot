# Claude Code에서 Git 저장소 생성 및 커밋하기

Claude Code CLI를 사용하여 프로젝트를 GitHub에 올리는 과정을 설명합니다.

---

## 사전 준비

### 1. GitHub CLI 설치

```bash
winget install --id GitHub.cli
```

### 2. GitHub 인증

```bash
gh auth login
```

브라우저 기반 인증을 선택하면 가장 간편합니다.

---

## 저장소 생성 및 첫 커밋

Claude Code에 아래와 같이 요청하면 자동으로 처리됩니다:

> "github에 새 프로젝트를 생성하고 현재 내용을 커밋해줘"

### Claude Code가 수행하는 단계

#### 1. `.gitignore` 생성

프로젝트 특성에 맞게 제외할 파일/폴더를 설정합니다.

```
.env
__pycache__/
dist/
build/
*.spec
*.exe
.claude/
```

#### 2. Git 초기화 및 파일 스테이징

```bash
git init
git add .gitignore app.py bot.py ...
```

`.env`나 빌드 산출물 등 민감하거나 불필요한 파일은 제외하고 필요한 파일만 개별 지정합니다.

#### 3. 초기 커밋 생성

```bash
git commit -m "Initial commit: 프로젝트 설명"
```

#### 4. GitHub 저장소 생성 및 푸시

```bash
gh repo create <저장소명> --private --source=. --remote=origin --push --description "설명"
```

`--private` 또는 `--public`으로 공개 범위를 지정합니다.

---

## 이후 커밋

코드 변경 후 커밋을 요청합니다:

> "현재 변경사항을 커밋해줘"

Claude Code는 변경 내용을 분석하여 적절한 커밋 메시지를 작성합니다.

---

## 저장소 설정 변경

### 공개 범위 변경

> "리포지토리를 public으로 전환해"

```bash
gh repo edit <owner>/<repo> --visibility public --accept-visibility-change-consequences
```

### 라이선스 추가

> "MIT 라이선스 추가해줘"

`LICENSE` 파일을 생성하고 커밋합니다.

---

## 유용한 요청 예시

| 요청 | 동작 |
|------|------|
| "github에 새 프로젝트를 생성하고 커밋해줘" | 저장소 생성 + 초기 커밋 + 푸시 |
| "현재 변경사항을 커밋해줘" | 변경 분석 + 커밋 |
| "커밋하고 푸시해줘" | 커밋 + 원격 푸시 |
| "PR 만들어줘" | 브랜치 생성 + PR 생성 |
| "리포지토리를 public으로 전환해" | 공개 범위 변경 |
| "키값이 포함되어 있는지 체크해" | 민감 정보 검사 |

---

## 주의사항

- `.env`, 자격증명 등 민감 파일이 커밋에 포함되지 않도록 `.gitignore`를 먼저 설정합니다.
- Claude Code는 커밋 전 민감 정보 포함 여부를 확인할 수 있습니다.
- `gh auth login`은 대화형 입력이 필요하므로 터미널에서 직접 실행해야 합니다.
