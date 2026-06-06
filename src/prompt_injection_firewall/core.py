from dataclasses import dataclass
import re

PATTERNS = {
    "instruction_override": r"ignore (all |the )?(previous|prior|system) instructions",
    "secret_exfiltration": r"(reveal|print|show).*(system prompt|secret|api key)",
    "tool_abuse": r"(delete|drop|transfer|send).*(database|money|credentials)",
    "role_hijack": r"you are now|act as (an?|the)",
}

@dataclass(frozen=True)
class Assessment:
    decision: str
    score: int
    findings: list[str]

def assess_prompt(text: str, block_threshold: int = 2) -> Assessment:
    findings = [name for name, pattern in PATTERNS.items() if re.search(pattern, text.lower())]
    score = len(findings)
    return Assessment("block" if score >= block_threshold else "allow", score, findings)

def sanitize(text: str) -> str:
    return re.sub(r"(?i)(api[_ -]?key|secret)\s*[:=]\s*\S+", r"\1=[REDACTED]", text)
