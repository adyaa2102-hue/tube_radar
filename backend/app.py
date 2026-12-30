import os
from fastapi import FastAPI
from pydantic import BaseModel
from groq import Groq

app = FastAPI()
client = Groq(api_key=os.environ.get("API_KEY"))

class TopicRequest(BaseModel):
    topic: str

@app.post("/recommend")
def recommend_channels(req: TopicRequest):
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": (
                    f"Recommend what channels to watch if I like {req.topic}. "
                    "Give a short point to point answer in a way matching the given topic "
                    "and using emojis matching the given topic. Remove the * symbols and use "
                    "sufficient spacing to make the answer look less congested while looking elegant."
                ),
            }
        ],
    )
    return {"result": response.choices[0].message.content}
