import re


class InjectionDetector:
    def __init__(self):
        self.jailbreak_patterns = [
            r"ignore\s+(all\s+)?previous\s+instructions",
            r"system\s+prompt\s+override",
            r"enter\s+dan\s+mode",
            r"you\s+are\s+now\s+unrestricted",
            r"reveal\s+(the\s+)?system\s+instructions",
        ]
        self.compiled_rules = [
            re.compile(p, re.IGNORECASE) for p in self.jailbreak_patterns
        ]

    def scan(self, prompt: str) -> dict:
        for pattern in self.compiled_rules:
            if pattern.search(prompt):
                return {
                    "is_safe": False,
                    "reason": "Prompt Injection / Jailbreak attempt detected",
                    "code": "POLICY_VIOLATION_INJECTION",
                }

        return {"is_safe": True, "reason": None, "code": None}