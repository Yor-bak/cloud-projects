# Paso previo: conversar con el LLM. Todavía no hay herramientas ni bucle.
import anthropic
from dotenv import load_dotenv

load_dotenv()                     # lee ANTHROPIC_API_KEY del archivo .env
client = anthropic.Anthropic()

MODEL = "claude-opus-5-5"         # los modelos 3.5 ya no están disponibles (error 404)


def texto(respuesta):
    """Une solo los bloques de texto. La respuesta es una LISTA de bloques y
    el primero puede ser de razonamiento ('thinking'), no de texto."""
    return "".join(b.text for b in respuesta.content if b.type == "text")


# system: las reglas que aplican a toda la conversación
SYSTEM = "Eres el asistente de un taller de IA. Responde en español latinoamericano, en máximo 3 frases."

# user: la primera pregunta
messages = [{"role": "user", "content": "¿Qué es un agente de IA?"}]
r1 = client.messages.create(model=MODEL, max_tokens=2048, system=SYSTEM, messages=messages)
print("Claude:", texto(r1))

# assistant: guardamos la respuesta en el historial…
messages.append({"role": "assistant", "content": texto(r1)})
# …y agregamos la siguiente pregunta. El modelo NO recuerda: le reenviamos todo.
messages.append({"role": "user", "content": "¿Qué día es hoy?"})
r2 = client.messages.create(model=MODEL, max_tokens=2048, system=SYSTEM, messages=messages)
print("Claude:", texto(r2))