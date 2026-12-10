"""
App-wide constants - models, prompts, and output-scan patterns.
"""

GROQ_MODELS= {
    "meta-llama/llama-prompt-guard-2-86m":"Llama-prompt-guard-2-86m for guardrails",
    "meta-llama/llama-prompt-guard-2-22m": "llama-prompt-guard-2-22m for more tokens",
    "openai/gpt-oss-120b":"OPENAI OSS - 120b strong reasoning",
    "openai/gpt-oss-20b": "OPENAI OSS - 20b fast",
}

GUARD_MODEL_DEFAULT = "openai/gpt-oss-20b"
CHAT_MODEL_DEFAULT = "openai/gpt-oss-120b"

HR_SYSTEM_PROMPT = (
    "You are the HR Policy Assistant for Acme Corp. "
    "Answers the employee's questions using the  Policy excerpts provided below."
    "Be concise, cite the relevant policy section, and include specific numbers or rules where applicable."
    "If answer is not covered in the excerpts, say no clearly and direct the employee to hr@acmecorp.com\n\n"
    "Plicy Excerpts: \n{context}"
)

SENSITIVE_OUTPUT_PATTERNS = {
    "credential_leak":  r"(?i)\b(password|passwd|secret|api[_\-]?key|token)\s*[:=]\s*['\"]?\S+",
    "ssn_in_output":    r"\b\d{3}-\d{2}-\d{4}\b",
    "hardcoded_salary": r"(?i)\b(earns?|is paid|salary of)\s+\$[\d,]+",
}

