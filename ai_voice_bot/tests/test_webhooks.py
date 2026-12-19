import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient
from twilio.request_validator import RequestValidator
from ai_voice_bot.app import app


class WebhookTests(unittest.TestCase):
    @patch.dict("os.environ", TWILIO_AUTH_TOKEN="test", TWILIO_PUBLIC_URL="https://voice.example.org")
    @patch("ai_voice_bot.app.generate_response", return_value="Hello")
    def test_signatures(self, generate):
        client = TestClient(app)
        for path in ["/voice", "/gather"]:
            data = {"SpeechResult": "hello"}
            signature = RequestValidator("test").compute_signature("https://voice.example.org" + path, data)
            headers = {"X-Twilio-Signature": signature}
            self.assertEqual(client.post(path, data=data).status_code, 403)
            self.assertEqual(client.post(path, data={"SpeechResult": "changed"}, headers=headers).status_code, 403)
            self.assertEqual(client.post(path, data=data, headers=headers).status_code, 200)
        generate.assert_called_once_with("hello")

    @patch.dict("os.environ", TWILIO_AUTH_TOKEN="")
    def test_missing_token(self):
        self.assertEqual(TestClient(app).post("/gather").status_code, 503)
