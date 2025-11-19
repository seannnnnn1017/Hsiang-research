from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: list[ChatMessage]


LM_STUDIO_URL = "http://localhost:1234/v1/chat/completions"
MODEL_NAME = "meta-llama-3.1-8b-instruct"   # 例如： "qwen2.5:7b"

@app.post("/chat")
def chat(req: ChatRequest):

    # system prompt：告知模型標記規則
    system_prompt = (
        "不准使用簡體字。請用繁體中文回答。"
        "你是一個對話型助理。使用者會在輸入中使用標記："
        "使用 $...$ 表示 Markdown 內容（包含行內或區塊），"
        "使用 %%...%% 表示 LaTeX（僅純 LaTeX 數學或公式）。\n\n"
        "回覆時請保留並回傳這些標記原文，不要移除或轉換成其他符號；"
        "對於 LaTeX，僅在 %% %% 內輸出純 LaTeX 內容；"
        "不要在回覆中額外解釋標記規則或插入多餘格式。"
    )

    payload = {
        "model": MODEL_NAME,
        "messages": [
            # 先放 system 提示，讓模型知道標記規則
            {"role": "system", "content": system_prompt},
            # 接著把使用者傳來的對話逐條放入
            *[
                {"role": m.role, "content": m.content}
                for m in req.messages
            ],
        ]
    }

    res = requests.post(LM_STUDIO_URL, json=payload)
    data = res.json()

    reply = data["choices"][0]["message"]["content"]

    return {"reply": reply}

