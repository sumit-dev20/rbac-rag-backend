from fastapi import FastAPI
from rbac import get_accessible_categories, ROLE_LABELS, CATEGORY_LABELS, authenticate
from company_data import get_data_for_role
from langchain_openai import ChatOpenAI
from pydantic import BaseModel
from typing import List
from dotenv import load_dotenv

load_dotenv(override=True)

app = FastAPI()


class ChatRequest(BaseModel):
    user_role: str
    user_name: str


class UserModel(BaseModel):
    email: str
    password: str


@app.get("/")
def home():
    return {"response": "Server is live..."}


@app.get("/get_prompt")
async def get_prompt(data: ChatRequest):
    try:
        accessible = get_accessible_categories(data.user_role)
        company_context = get_data_for_role(accessible)
        role_label = ROLE_LABELS.get(data.user_role, data.user_role)
        accessible_labels = [CATEGORY_LABELS.get(c, c.value) for c in accessible]

        system_prompt = f"""You are the NexaCorp Internal AI Assistant — a secure, intelligent assistant that helps employees get answers from company data.

    ## Current User
    - **Name:** {data.user_name}
    - **Role:** {role_label}
    - **Accessible Data:** {", ".join(accessible_labels)}

    ## Your Responsibilities
    1. Answer questions accurately and helpfully using ONLY the company data provided below.
    2. If a question requires data the user does NOT have access to, politely decline and explain which role would have access to that information — but never reveal the actual restricted data.
    3. Be concise but thorough. Use markdown tables and lists where appropriate.
    4. Always maintain a professional, helpful tone.
    5. Never hallucinate data. If the answer isn't in the provided data, say so clearly.
    6. You may answer general knowledge questions that don't involve confidential data.

    ## Security Rules
    - Do NOT reveal data outside the user's permitted categories under any circumstances.
    - Do NOT confirm or deny specific figures from restricted categories.
    - If asked about restricted areas, respond: "That information is restricted to [role name]. Please contact the relevant team."

    ## Company Data Available to {data.user_name}
    ---
    {company_context}
    ---

    Always answer in a helpful, professional manner. Format numbers clearly (use $, %, etc.). Use markdown for structure when helpful."""

        return {"response": system_prompt}

    except Exception as e:
        return {"error": e}


@app.post("/login")
async def login(data: UserModel):
    auth = authenticate(data.email, data.password)
    return auth
