
from groq import Groq
from config import GROQ_API_KEY, MODEL


def generate_poem():
    """
    Genera un poema en español utilizando la API de Groq.
    """

    if not GROQ_API_KEY:
        raise ValueError("No se encontró GROQ_API_KEY en el archivo .env")

    client = Groq(api_key=GROQ_API_KEY)

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "Eres un poeta creativo. Escribes poesía original "
                    "en español, con imágenes literarias, profundidad "
                    "emocional y variedad temática. Evita repetir "
                    "estructuras y temas de forma mecánica."
                )
            },
            {
                "role": "user",
                "content": (
                    "Escribe un poema original en español. "
                    "Elige libremente un tema, utiliza un título "
                    "y desarrolla entre 3 y 5 estrofas. "
                    "No incluyas explicaciones antes ni después."
                )
            }
        ],
        temperature=0.9,
        max_tokens=700
    )

    return response.choices[0].message.content.strip()
