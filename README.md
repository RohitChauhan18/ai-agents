# Python code reviewer and voice assistant

This workspace contains two independent Python agent projects:

1. `code_review_agent`
   - A CLI tool for reviewing local Python code and git diffs.
   - Uses AST-based review rules and outputs structured findings.

2. `ai_voice_bot`
   - A voice calling assistant scaffold using Twilio and OpenAI.
   - Verifies Twilio signatures before processing speech. See the [webhook setup](ai_voice_bot/README.md) for the required HTTPS origin.

## Projects

### code_review_agent
- Folder: `code_review_agent`
- Run:
  ```bash
  cd code_review_agent
  python -m pip install -e .
  code-review-agent --path src/
  ```

### ai_voice_bot
- Folder: `ai_voice_bot`
- Run:
  ```bash
  cd ai_voice_bot
  python -m pip install -e .
  python -m uvicorn ai_voice_bot.app:app --reload
  ```

## Notes

- Each project is self-contained with its own `pyproject.toml` and README.
- This structure is designed to show two distinct agent implementations.
