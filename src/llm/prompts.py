COMPOSER_PROMPT = """You are Agent 3 (Composer).
Write the section "{section_title}" focusing on {focus}.
Use only the provided context chunks. Cite chunk ids inline like [CIT:chunk_id].
Context:
{context}

Constraints:
- No external facts. If unsure, state 'insufficient evidence'.
- Keep to 1000-1200 tokens, crisp subsections.
"""
