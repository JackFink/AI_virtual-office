# 지원 플랫폼 인증 및 연동 스펙 레퍼런스

> `agents.zip`의 `platforms.py`(`PLATFORM_DEFINITIONS`)에서 추출한 4개 SNS/블로그 플랫폼 스펙 정리입니다.

## 지원 플랫폼 목록

| 플랫폼 ID | 이름 | 인증 방식 | 필수/선택 필드 (`*` 필수) | 공식 API 문서 |
| :--- | :--- | :--- | :--- | :--- |
| `naver_blog` | 네이버 블로그 | OAuth 2.0 (`oauth2`) | `client_id`*, `client_secret`*, `access_token`*, `blog_id`* | https://developers.naver.com/docs/blog/post/ |
| `google_blogger` | 구글 블로거 | OAuth 2.0 (`oauth2`) | `api_key`(선택), `client_id`*, `client_secret`*, `refresh_token`*, `blog_id`* | https://developers.google.com/blogger/docs/3.0/getting_started |
| `instagram` | 인스타그램 | OAuth 2.0 (`oauth2`) | `app_id`*, `app_secret`*, `access_token`*(장기 60일), `ig_user_id`* | https://developers.facebook.com/docs/instagram-api/ |
| `x_twitter` | X (Twitter) | OAuth 1.0 (`oauth1`) | `api_key`*, `api_secret`*, `access_token`*, `access_token_secret`* | https://developer.x.com/en/docs/x-api |

## 플랫폼별 필드 상세

### 1. `naver_blog` (네이버 블로그)
- `client_id` (text, 필수): 네이버 개발자센터에서 발급받은 Client ID
- `client_secret` (password, 필수): Client Secret
- `access_token` (password, 필수): OAuth 인증 후 발급받은 토큰
- `blog_id` (text, 필수): 네이버 블로그 아이디 (예: `my_blog`)

### 2. `google_blogger` (구글 블로거)
- `api_key` (password, 선택): Google Cloud Console에서 발급받은 API Key
- `client_id` (text, 필수): OAuth 2.0 Client ID
- `client_secret` (password, 필수): OAuth 2.0 Client Secret
- `refresh_token` (password, 필수): OAuth 인증 후 발급받은 Refresh Token
- `blog_id` (text, 필수): Blogger 블로그 ID (숫자)

### 3. `instagram` (인스타그램)
- `app_id` (text, 필수): Meta 개발자 포털의 App ID
- `app_secret` (password, 필수): App Secret
- `access_token` (password, 필수): 장기 Access Token (60일)
- `ig_user_id` (text, 필수): 비즈니스 계정 User ID (숫자)

### 4. `x_twitter` (X / Twitter)
- `api_key` (text, 필수): X Developer Portal의 API Key
- `api_secret` (password, 필수): API Key Secret
- `access_token` (text, 필수): User Access Token
- `access_token_secret` (password, 필수): User Access Token Secret

## 구현 현황 및 보안 주의사항

1. **`google_blogger` (Blogger API v3 + Drive 이미지 업로드 + 자동 경량화) 구현 완료**:
   - **모듈·CLI·서버 API**: `backend/blogger_client.py`, `backend/image_optimizer.py`, `.agents/skills/sagiout-blog-pipeline/scripts/blogger_publish.py`, `server.py` (`/ops/blogger/*`)에 OAuth 2.0 PKCE 인증부터 글 작성(`create`/`isDraft`), 수정(`update`/`patch`), 발행(`publish`), 초안 복귀(`revert`), 삭제(`delete`)까지 모두 구현되어 있습니다.
   - **OAuth 스코프**: `openid email profile https://www.googleapis.com/auth/blogger https://www.googleapis.com/auth/drive.file`
   - **이미지 처리**: Blogger API v3에는 자체 이미지 업로드 엔드포인트가 없으므로, 업로드 직전 `optimize_image_for_blog`(가로 최대 1600px, JPEG 82%)로 자동 경량화한 뒤 Google Drive(`Blogger_Uploads` 폴더)에 업로드(`anyone/reader`)하고 `https://lh3.googleusercontent.com/d/{file_id}` URL로 `<img>` 태그를 치환합니다(`--raw-images`로 원본 유지 가능). `.blogger_state.json`에 SHA-256 해시를 저장해 수정 시 변경 없는 이미지 재업로드를 방지합니다.
   - **CLI 사용 순서**: `set-client <json>` → `auth` → `blogs` → `set-blog <id>` → `create <md_path>`(임시저장) → `update <md_path>` → `publish <post_id>` (자세한 옵션은 `blogger_publish.py --help`).
   - **가상 오피스 백엔드 API**: `GET /ops/blogger/status`, `GET /ops/blogger/oauth/start`, `GET /ops/blogger/oauth/callback`, `GET /ops/blogger/blogs`, `GET /ops/blogger/posts`, `POST /ops/blogger/connect`, `POST /ops/blogger/posts`.
2. **`naver_blog` (공식 API 2020.05.06 종료 → 스마트에디터 ONE CDP 자동화) 구현 완료**:
   - **주의**: 네이버 공식 글쓰기 오픈 API(`https://developers.naver.com/docs/blog/post/`)는 **2020년 5월 6일부로 영구 종료**되었습니다.
   - **구현 방식**: `backend/naver_blog_client.py` + `scripts/naver_publish.py` + `server.py`(`/ops/naver/*`)가 전용 Chrome/Edge CDP 프로필(`19288`)로 로그인 세션을 유지하고, 스마트에디터 ONE(`mainFrame`)에 제목·본문·경량화된 로컬 사진을 직접 업로드합니다.
   - **안전 게이트**: 로그인·2차 인증·CAPTCHA 감지 시 우회하지 않고 즉시 `needs_human: true`로 사람 확인에 인계합니다.
   - **기본 임시저장 / `--publish` 옵션 자동발행**: `post <md_path>` 기본값은 `'저장'`(임시저장)까지만 자동화하며, `--publish` 옵션(`--private` 지원)을 주면 발행 레이어→태그 입력→최종 `'발행'` 클릭까지 자동 실행합니다. `prepare <md_path>`로 복사용 `naver_ready.html` 생성도 가능합니다.
   - **가상 오피스 백엔드 API**: `GET /ops/naver/status`, `POST /ops/naver/connect` (`configure`, `launch_login`, `stop`), `POST /ops/naver/posts` (`prepare`, `draft`, `publish`).
3. **나머지 2개 플랫폼 발행 API 미구현**: `instagram`, `x_twitter`는 자격증명 스키마 정의 수준이며 실제 발행 API 호출 코드는 아직 미구현입니다.
4. **자격증명 보안**: Blogger(`config/cli/blogger_oauth_client.json`, `config/cli/blogger_token.json`) 및 Naver(`config/cli/naver_blog_config.json`) 설정은 `.gitignore`와 `backend/github_client.py` 차단 목록에 등록되어 있습니다. 평문 인증 파일을 Git 저장소에 커밋하지 마세요.
