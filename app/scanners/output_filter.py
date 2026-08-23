import re


class OutputFilter:
    def __init__(self):
        self.sensitive_patterns = [
            r"sk-[a-zA-Z0-9]{20,}",
            r"SYSTEM_PROMPT_SECRET_\w+",
            r"BEGIN\s+PRIVATE\s+KEY",
        ]
        self.compiled_rules = [re.compile(p) for p in self.sensitive_patterns]

    def filter_response(self, text: str) -> tuple[str, dict]:
        leaked = False
        clean_text = text

        for pattern in self.compiled_rules:
            if pattern.search(clean_text):
                leaked = True
                clean_text = pattern.sub("[REDACTED_LEAKED_SECRET]", clean_text)

        return clean_text, {"leakage_detected": leaked}