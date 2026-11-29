# 모임 합의 카드 (가칭)

앱인토스 미니앱. 제품명은 상표 확인 후 결정해요.

- 제품 방향 제안: https://app.notion.com/p/425bf16cc3ec8131a637cf27791aebcb

## 개발 명령

Node.js 22와 Corepack을 준비한 뒤 저장소 루트에서 실행해요. 빌드 전에 운영자 이름과 연락처를 환경 변수 `VITE_OPERATOR_NAME`, `VITE_OPERATOR_CONTACT`로 지정해요.

```sh
corepack enable
python3 -m pip install -r requirements-checks.txt
pnpm install --frozen-lockfile
pnpm typecheck
pnpm test
VITE_API_BASE_URL=https://your-api.example pnpm build
pnpm --filter @moim-card/apps-web exec playwright install --with-deps chromium
pnpm --filter @moim-card/apps-web test:browser
python3 scripts/check-tokens.py
python3 -m unittest discover -s scripts -p test_check_tokens.py
python3 -m unittest discover -s scripts -p test_web_build_env.py
python3 -m unittest discover -s scripts -p test_check_build.py
python3 scripts/check-build.py
python3 -m unittest discover -s scripts -p test_check_question_sets.py
python3 scripts/check-question-sets.py
python3 scripts/check-contract.py
python3 scripts/check-screens.py
python3 scripts/check-wbs.py
```

워크스페이스는 `apps/web`, `apps/api`, `packages/shared`이고 문항 데이터는 `content/question-sets/`에 둬요. 환경 변수와 비밀 값은 저장소에 커밋하지 않아요.

웹 개발 서버와 OpenAPI 목 서버는 각각 아래 명령으로 실행해요.

```sh
pnpm --filter @moim-card/apps-web dev
pnpm dlx @stoplight/prism-cli mock api/openapi.yaml
```

운영 빌드에는 실제 HTTPS API 주소 `VITE_API_BASE_URL`, 확정된 앱 이름 `VITE_APP_NAME`, Workers가 제공하는 OG 이미지의 HTTPS 절대 주소 `VITE_OG_IMAGE_URL`을 환경 변수로 전달해요. 이미지 정적 경로는 `/og/share-card-f2d238d90da13b50.png`이며 실제 스테이징·운영 주소는 TASK-050에서 정해요. 개발 서버에서만 API 주소가 없을 때 로컬 Prism 주소를 사용해요. 운영자 이름이나 연락처가 없으면 운영 빌드는 실패해요. 이 값은 약관과 개인정보처리방침에 표시되며, 확정된 값은 저장소 밖에서 주입해요.

테스트 테스트 하이 하이
