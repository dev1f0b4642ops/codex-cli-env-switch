#!/usr/bin/env python3
"""Generate .env / shell export snippets for OpenAI-compatible prepaid gateways."""
import argparse

def render(base_url: str, model: str, key_placeholder: str = "fv_your_key") -> str:
    b = base_url.rstrip("/")
    return (
        f"export OPENAI_BASE_URL={b}\n"
        f"export OPENAI_API_KEY={key_placeholder}\n"
        "# Quick curl smoke check:\n"
        f'curl -s {b}/chat/completions -H "Authorization: Bearer $OPENAI_API_KEY" '
        '-H "Content-Type: application/json" '
        f'-d \'{{"model":"{model}","messages":[{{"role":"user","content":"ping"}}]}}\'\n'
    )

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--base-url", default="https://fastvend.tavonilo.com/v1")
    p.add_argument("--model", default="gpt-6-luna")
    a = p.parse_args()
    print(render(a.base_url, a.model))
