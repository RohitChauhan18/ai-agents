import os

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException, Request
from twilio.request_validator import RequestValidator
from fastapi.responses import PlainTextResponse
from twilio.twiml.voice_response import Gather, VoiceResponse

from .ai_agent import generate_response

load_dotenv()

async def verified_form(request: Request):
    token = os.getenv("TWILIO_AUTH_TOKEN")
    origin = os.getenv("TWILIO_PUBLIC_URL", "").rstrip("/")
    if not token or not origin.startswith("https://"):
        raise HTTPException(503, "Webhook unavailable")
    signature = request.headers.get("X-Twilio-Signature")
    if not signature or request.headers.get("content-type", "").split(";")[0] != "application/x-www-form-urlencoded":
        raise HTTPException(403)
    form = await request.form()
    url = origin + request.url.path
    if request.url.query:
        url += "?" + request.url.query
    if not RequestValidator(token).validate(url, form, signature):
        raise HTTPException(403)
    return form


app = FastAPI(title="AI Calling Assistant")


@app.post("/voice")
async def voice(form=Depends(verified_form)):
    response = VoiceResponse()
    gather = Gather(
        input="speech",
        action="/gather",
        method="POST",
        timeout=5,
        speech_timeout="auto",
    )
    gather.say(
        "Hello. I am your AI calling assistant. Please tell me how I can help you today.",
        voice="alice",
    )
    response.append(gather)
    response.say("I did not receive your response. Goodbye.", voice="alice")
    return PlainTextResponse(str(response), media_type="application/xml")


@app.post("/gather")
def gather(form=Depends(verified_form)):
    SpeechResult = form.get("SpeechResult")
    response = VoiceResponse()
    if not SpeechResult:
        response.say("Sorry, I did not hear you clearly. Please try again later.", voice="alice")
        return PlainTextResponse(str(response), media_type="application/xml")

    ai_text = generate_response(SpeechResult)
    response.say(ai_text, voice="alice")
    response.hangup()
    return PlainTextResponse(str(response), media_type="application/xml")


def main() -> None:
    import uvicorn

    uvicorn.run(
        "ai_voice_bot.app:app",
        host="127.0.0.1",
        port=int(os.getenv("PORT", 8000)),
        reload=False,
    )
