import os
from fastapi import FastAPI, Form
from fastapi.responses import PlainTextResponse
from dotenv import load_dotenv
import openai
from twilio.twiml.messaging_response import MessagingResponse
from twilio.twiml.voice_response import VoiceResponse, Gather

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise RuntimeError("OPENAI_API_KEY no está configurada. Copia .env.example a .env y añade tu clave.")

openai.api_key = OPENAI_API_KEY

SYSTEM_PROMPT = (
    "Eres un asistente conversacional en español. Responde de forma clara, útil y amable. "
    "Si te preguntan por algo de la vida cotidiana, ofrece ayuda práctica y breve."
)

app = FastAPI()


def generar_respuesta_openai(texto_usuario: str) -> str:
    if not texto_usuario:
        return "No entendí tu mensaje. ¿Puedes escribirlo o decirlo de nuevo?"

    completion = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": texto_usuario},
        ],
        temperature=0.7,
        max_tokens=450,
    )

    return completion.choices[0].message.content.strip()


@app.get("/")
def root():
    return {
        "message": "Bot de WhatsApp y voz listo. Envía mensajes POST a /whatsapp y /voice con Twilio."
    }


@app.post("/whatsapp")
async def whatsapp_webhook(From: str = Form(...), Body: str = Form(...)):
    respuesta = generar_respuesta_openai(Body)
    twiml = MessagingResponse()
    twiml.message(respuesta)
    return PlainTextResponse(str(twiml), media_type="application/xml")


@app.post("/voice")
async def voice_webhook():
    response = VoiceResponse()
    gather = Gather(
        input="speech dtmf",
        action="/voice/gather",
        method="POST",
        timeout=5,
        speech_timeout="auto",
        hints="hola, quiero ayuda, pregunta, conversación",
    )
    gather.say(
        "Hola, soy tu asistente de voz. Dime lo que quieras y te responderé.",
        voice="alice",
        language="es-ES",
    )
    response.append(gather)
    response.redirect("/voice")
    return PlainTextResponse(str(response), media_type="application/xml")


@app.post("/voice/gather")
async def voice_gather(SpeechResult: str = Form(None), Digits: str = Form(None)):
    texto = SpeechResult or Digits or ""
    response = VoiceResponse()

    if not texto:
        response.say(
            "No pude escuchar tu mensaje. Intenta de nuevo por favor.",
            voice="alice",
            language="es-ES",
        )
        response.redirect("/voice")
        return PlainTextResponse(str(response), media_type="application/xml")

    respuesta = generar_respuesta_openai(f"El usuario dijo: {texto}")
    response.say(respuesta, voice="alice", language="es-ES")
    response.redirect("/voice")
    return PlainTextResponse(str(response), media_type="application/xml")
