import re
from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine


class PIISanitizer:
    def __init__(self):
        self.analyzer = AnalyzerEngine()
        self.anonymizer = AnonymizerEngine()
        self.api_key_pattern = re.compile(
            r'(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*["\']?([a-zA-Z0-9_\-]{16,})["\']?'
        )

    def sanitize(self, text: str) -> tuple[str, dict]:
        # 1. High-confidence regex scrub for secret keys
        cleaned_text = self.api_key_pattern.sub(r'\1: [REDACTED_SECRET]', text)

        # 2. Presidio NLP scan for standard PII entities
        results = self.analyzer.analyze(
            text=cleaned_text,
            entities=["EMAIL_ADDRESS", "PHONE_NUMBER", "CREDIT_CARD", "US_SSN"],
            language="en",
        )

        anonymized = self.anonymizer.anonymize(
            text=cleaned_text, analyzer_results=results
        )

        metadata = {
            "pii_detected": len(results) > 0 or ("REDACTED_SECRET" in cleaned_text),
            "entities_found": [r.entity_type for r in results],
        }
        return anonymized.text, metadata