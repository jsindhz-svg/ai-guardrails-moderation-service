from fastapi import FastAPI
from pydantic import BaseModel
from app.core.engine import GuardrailEngine

app = FastAPI(
    title="AI Real-Time Guardrails Proxy Service",
    version="1.0.0",
    description="Low-latency moderation proxy for LLM input/output safety",
)

engine = GuardrailEngine()


class ProxyRequest(BaseModel):
    model: str = "llama3.2"
    prompt: str


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/v1/chat/guardrail-proxy")
async def guardrail_proxy(request: ProxyRequest):
    sanitized_prompt, completion, audit_meta = await engine.process_pipeline(
        request.prompt
    )

    return {
        "status": "SUCCESS",
        "sanitized_input": sanitized_prompt,
        "completion": completion,
        "audit": audit_meta,
    }