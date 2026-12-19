# AI Calling Assistant / Voice Bot

A starter Python project for building a voice-based AI assistant using Twilio and OpenAI.

## What it does

- accepts incoming calls via Twilio webhook
- asks the caller a question using TwiML
- captures speech input from Twilio
- sends the speech text to OpenAI for response generation
- responds back to the caller using Twilio voice

## Setup

1. Copy `.env.example` to `.env` and fill in your credentials.
2. Install dependencies:

```bash
python -m pip install -e .
```

3. Run the app:

```bash
python -m uvicorn ai_voice_bot.app:app --reload
```

4. Expose your local server to the internet with a tool like `ngrok`.
5. Set `TWILIO_PUBLIC_URL` to the public HTTPS origin (for example `https://voice.example.org`) without a path. Set `TWILIO_AUTH_TOKEN` to the matching account token and restart the server. Both endpoints reject unsigned requests.
6. Configure your Twilio phone number webhook to `POST` to `/voice`.

## Environment variables

- `TWILIO_ACCOUNT_SID`
- `TWILIO_AUTH_TOKEN`
- `TWILIO_PHONE_NUMBER`
- `OPENAI_API_KEY`
- `PORT` (optional, default `8000`)

## Notes

This is a scaffold to help you get started. You can extend it with:

- session state tracking
- more advanced call routing
- multiple languages
- better prompt engineering
- local ASR / TTS support
