import os
from typing import Protocol

class LLM(Protocol):
    def complete(self, prompt: str, temperature: float=0.2) -> str: ...
    def count_tokens(self, text: str) -> int: ...

class OpenAILLM:
    def complete(self, prompt: str, temperature: float=0.2) -> str:
        from openai import OpenAI
        api_key = os.getenv("OPENAI_API_KEY")
        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        if not api_key:
            # Log error; raise or fallback
            raise RuntimeError("OPENAI_API_KEY not set")
        try:
            client = OpenAI(api_key=api_key)
            r = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                temperature=temperature,
            )
            return r.choices[0].message.content
        except Exception as e:
            # Log detailed error
            raise RuntimeError(f"OpenAI completion error: {e}")

    def count_tokens(self, text: str) -> int:
        return max(1, len(text.split()) // 0.75)
