# CLAUDE.md

Guidance for Claude Code (and similar agents) working in this repository.

## What this repo is

Bot theo dõi Gmail inbox realtime (poll 15s) → tóm tắt email mới bằng OpenAI → gửi kết quả qua Telegram.

```
src/main.py      # entrypoint: Gmail auth, poll loop, gọi OpenAI, gửi Telegram
src/config.py    # đọc config/env
```

## Ràng buộc bảo mật — quan trọng

- **Không bao giờ commit**: `.env`, `credentials.json`, `client_secret_*.json`, `token.pkl` — đã có trong `.gitignore`. Đây là OAuth credentials Gmail + API key thật, không phải placeholder.
- `bot.log` (log runtime) từng bị track nhầm (đã untrack, thêm rule `*.log`) — log có thể chứa path máy cá nhân hoặc tên file credential, không commit lại.
- Không hard-code `OPENAI_API_KEY`, `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` — đọc qua `.env`/`config.py` như code hiện tại đang làm.

## Kiểm thử an toàn

Không có Gmail OAuth thật/API key trong môi trường agent:
```bash
python -c "import ast; ast.parse(open('src/main.py').read())"  # syntax check
```
Không chạy `python src/main.py` thật (sẽ cố mở OAuth flow / gọi API thật).
