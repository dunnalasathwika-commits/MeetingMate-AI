import os
import asyncio
from dotenv import load_dotenv
from groq import Groq
from hindsight_client import Hindsight

load_dotenv()

BANK_ID = "meetingmate-ai"

groq_client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def get_memory_client():
    return Hindsight(
        base_url=os.getenv("HINDSIGHT_API_URL"),
        api_key=os.getenv("HINDSIGHT_API_KEY")
    )


# Save meeting notes in Hindsight
def save_meeting(contact, notes):

    async def task():
        client = get_memory_client()

        try:
            await client.aretain(
                bank_id=BANK_ID,
                content=f"Contact: {contact}. Meeting notes: {notes}",
                context="MeetingMate AI meeting history"
            )

            return "Meeting saved successfully in Hindsight!"

        finally:
            await client.aclose()

    return asyncio.run(task())


# Prepare a meeting using previous memories
def prepare_meeting(contact, agenda):

    async def task():
        client = get_memory_client()

        try:
            memories = await client.arecall(
                bank_id=BANK_ID,
                query=f"Previous meetings, promises and preferences about {contact}"
            )

            memory_text = "\n".join(
                item.text for item in memories.results
            ) or "No previous meetings found."

            insights = await client.areflect(
                bank_id=BANK_ID,
                query=f"Prepare useful insights about {contact}. Agenda: {agenda}"
            )

            prompt = f"""
Prepare a personalized meeting brief.

Contact: {contact}
Agenda: {agenda}
Previous memories: {memory_text}
Memory insights: {insights.text}

Include:
1. Previous meeting summary
2. Contact preferences
3. Pending tasks
4. Important discussion points
5. Suggested questions

Do not invent missing information.
"""

            response = groq_client.chat.completions.create(
                model=os.getenv(
                    "GROQ_MODEL",
                    "openai/gpt-oss-120b"
                ),
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            return response.choices[0].message.content

        finally:
            await client.aclose()

    return asyncio.run(task())