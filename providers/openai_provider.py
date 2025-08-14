
import os, requests

OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
OPENAI_BASE_URL = os.environ.get('OPENAI_BASE_URL', 'https://api.openai.com/v1')
DEFAULT_OPENAI_MODEL = os.environ.get('OPENAI_MODEL', 'gpt-4o-mini')

def analyze_with_openai(user_prompt: str, system_instruction: str, model_override: str = 'DEFAULT') -> str:
    if not OPENAI_API_KEY:
        raise RuntimeError('OPENAI_API_KEY belum diset di environment.')

    model = DEFAULT_OPENAI_MODEL if model_override == 'DEFAULT' else model_override

    url = f"{OPENAI_BASE_URL}/chat/completions"
    headers = {
        'Authorization': f'Bearer {OPENAI_API_KEY}',
        'Content-Type': 'application/json',
    }
    payload = {
        'model': model,
        'messages': [
            {'role': 'system', 'content': system_instruction},
            {'role': 'user', 'content': user_prompt},
        ],
        'temperature': 0.2,
    }
    resp = requests.post(url, headers=headers, json=payload, timeout=120)
    resp.raise_for_status()
    data = resp.json()
    try:
        return data['choices'][0]['message']['content']
    except Exception:
        return str(data)
