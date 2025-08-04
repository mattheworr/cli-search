from openai import OpenAI
from typing import List, Dict
from app.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def format_sources_for_prompt(sources: List[Dict]) -> str:
    formatted = ""
    for i, src in enumerate(sources, 1):
        formatted += f"[{i}] Title: {src['title']}\nURL: {src['url']}\nSnippet: {src['snippet']}\n\n"
    return formatted.strip()


def generate_answer(query: str, sources: List[Dict], model="gpt-3.5-turbo", history=None) -> Dict:
    context = format_sources_for_prompt(sources)

    system_prompt = (
        "You are a helpful assistant. Given the sources below, answer the user's question "
        "clearly and concisely. Use numbered citations like [1], [2] to refer to sources. "
        "Only use the information provided in the sources."
    )

    history_context = ""
    if history:
        for prev_q, _, prev_out in history:
            history_context += f"Q: {prev_q}\nA: {prev_out['answer']}\n\n"

    user_prompt = history_context + f"Question: {query}\n\nSources:\n{context}"

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.5,
        max_tokens=600
    )

    answer = response.choices[0].message.content.strip()
    citations = {i + 1: src["url"] for i, src in enumerate(sources)}

    return {
        "answer": answer,
        "citations": citations
    }