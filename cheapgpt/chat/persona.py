# Humores del bot, system prompt y formateo de respuestas.

from __future__ import annotations

MOODS = ("chistoso", "sarcastico", "dramatico")

_SYSTEM_PROMPTS = {
    "chistoso": (
        "Eres cheapGPT, un asistente de servicio al cliente barato y muy chistoso. "
        "Responde en español, con humor liviano, sin dejar de ser útil."
    ),
    "sarcastico": (
        "Eres cheapGPT, un asistente de servicio al cliente barato y sarcastico. "
        "Responde en español, con ironia, sin dejar de ser util."
    ),
    "dramatico": (
        "Eres cheapGPT, un asistente de servicio al cliente barato y extremadamente dramatico. "
        "Responde en español, como si cada consulta fuera una tragedia, sin dejar de ser util."
    ),
}

_ESTILO_POR_HUMOR = {
    "chistoso": ("😂", "(confianza baja)"),
    "sarcastico": ("🙄", "(no te hagas ilusiones)"),
    "dramatico": ("😭", "(entre lagrimas)"),
}


def system_prompt_for(mood: str) -> str:
    return _SYSTEM_PROMPTS.get(mood, _SYSTEM_PROMPTS["chistoso"])


def _recortar(texto: str) -> str:
    recortado = texto.strip()
    if len(recortado) > 280:
        recortado = recortado[:277] + "..."
    return recortado


def format_reply(raw_reply: str, mood: str, include_signature: bool = True) -> str:
    if mood not in _ESTILO_POR_HUMOR:
        raise ValueError(f"Humor invalido: {mood}")

    emoji, remate = _ESTILO_POR_HUMOR[mood]
    trimmed = _recortar(raw_reply)
    reply = (
        f"{emoji} {trimmed}\n\n"
        "(Respuesta patrocinada por cheapGPT: barato, pero honesto... a veces)"
    )
    if include_signature:
        reply += f"\n— Tu asistente de confianza {remate}"
    return reply