from groq import Groq
from sqlalchemy.orm import Session
from models.chat import Chat
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API"))

SYSTEM_PROMPT = "You are a helpful AI assistant."

def chat_with_memory(db: Session, user_message: str, file_text: str | None, has_image: bool):
    prompt = user_message

    if file_text:
        prompt += "\n\nAttached file content:\n" + file_text

    if has_image:
        prompt += "\n\nThe user uploaded an image."

    history = db.query(Chat).all()

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages += [{"role": h.role, "content": h.content} for h in history]
    messages.append({"role": "user", "content": prompt})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        temperature=0.7,
        max_completion_tokens=1024
    )

    reply = response.choices[0].message.content

    db.add(Chat(role="user", content=prompt))
    db.add(Chat(role="assistant", content=reply))
    db.commit()

    return reply
