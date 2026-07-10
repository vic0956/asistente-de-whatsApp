# Bot de WhatsApp y voz

Este proyecto crea un bot de chat que puede responder en WhatsApp y en llamadas de voz usando FastAPI, Twilio y OpenAI.

## Requisitos

- Python 3.10+
- Cuenta de OpenAI con clave API
- Cuenta de Twilio con sandbox de WhatsApp y/o número de voz
- `ngrok` recomendado para exponer el servidor local a Twilio

## Instalación

1. Copia el ejemplo de entorno:

```bash
copy .env.example .env
```

2. Completa `.env` con tus credenciales:

- `OPENAI_API_KEY`
- `TWILIO_ACCOUNT_SID`
- `TWILIO_AUTH_TOKEN`
- `TWILIO_WHATSAPP_NUMBER`
- `TWILIO_PHONE_NUMBER`

3. Instala las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Configurar Twilio

### WhatsApp

1. En Twilio, configura el webhook de WhatsApp entrante a:

```
https://<tu-url-pública>/whatsapp
```

2. Activa sandbox de WhatsApp y usa el número de Twilio para enviar mensajes.

### Voz

1. En el número de Twilio con voz, configura el webhook de llamada entrante a:

```
https://<tu-url-pública>/voice
```

2. Cuando alguien llame, el bot escuchará lo que diga y responderá usando texto a voz.

## Notas

- Usa `ngrok http 8000` para pruebas locales y copia la URL que genere en la configuración de Twilio.
- El bot usa OpenAI para generar respuestas en español.
- Si quieres expandirlo, puedes agregar validación de seguridad Twilio o manejo de sesiones.
