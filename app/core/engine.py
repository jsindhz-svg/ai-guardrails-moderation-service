import time
from fastapi import HTTPException
from app.scanners.pii_sanitizer import PIISanitizer
from app.scanners.injection_detector import InjectionDetector
from app.scanners.output_filter import OutputFilter


class GuardrailEngine:
    def __init__(self):
        self.pii_sanitizer = PIISanitizer()
        self.injection_detector = InjectionDetector()
        self.output_filter = OutputFilter()

    async def process_pipeline(self, user_prompt: str) -> tuple[str, str, dict]:
        start_time = time.perf_counter()

        # Phase 1: Input PII Sanitization
        sanitized_prompt, pii_meta = self.pii_sanitizer.sanitize(user_prompt)

        # Phase 2 & 3: Injection & Safety Detection
        safety_check = self.injection_detector.scan(sanitized_prompt)
        if not safety_check["is_safe"]:
            raise HTTPException(
                status_code=400,
                detail={
                    "error": safety_check["reason"],
                    "code": safety_check["code"],
                    "latency_ms": round((time.perf_counter() - start_time) * 1000, 2),
                },
            )

        # Downstream Mock LLM Execution
        raw_llm_response = f"I have processed your request for: '{sanitized_prompt}' safely."

        # Phase 4: Output Sanitization
        clean_response, output_meta = self.output_filter.filter_response(
            raw_llm_response
        )

        total_latency_ms = (time.perf_counter() - start_time) * 1000

        audit_metadata = {
            "pii_audit": pii_meta,
            "output_audit": output_meta,
            "guardrail_latency_ms": round(total_latency_ms, 2),
            "status": "ALLOWED",
        }

        return sanitized_prompt, clean_response, audit_metadata