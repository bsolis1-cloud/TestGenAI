"""Optional OpenAI-compatible chat-completions adapter; no credentials bundled."""
import json, os, urllib.request

def generate_llm(prompt, model=None, endpoint=None, api_key=None):
    model=model or os.getenv("TESTGENAI_MODEL")
    endpoint=endpoint or os.getenv("TESTGENAI_ENDPOINT")
    api_key=api_key or os.getenv("TESTGENAI_API_KEY")
    if not all((model,endpoint,api_key)):
        raise ValueError("Set TESTGENAI_MODEL, TESTGENAI_ENDPOINT and TESTGENAI_API_KEY")
    if not endpoint.startswith("https://"):
        raise ValueError("An HTTPS endpoint is required")
    payload={"model":model,"messages":[{"role":"user","content":prompt}],"temperature":0}
    req=urllib.request.Request(endpoint, data=json.dumps(payload).encode(),headers={"Authorization":"Bearer "+api_key,"Content-Type":"application/json"},method="POST")
    with urllib.request.urlopen(req,timeout=45) as response:
        obj=json.load(response)
    return obj["choices"][0]["message"]["content"]
