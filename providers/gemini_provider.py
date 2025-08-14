
import os
import google.generativeai as genai

GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')
DEFAULT_GEMINI_MODEL = os.environ.get('GEMINI_MODEL', 'gemini-1.5-flash')

def analyze_with_gemini(user_prompt: str, system_instruction: str, model_override: str = 'DEFAULT') -> str:
    if not GEMINI_API_KEY:
        raise RuntimeError('GEMINI_API_KEY belum diset di environment.')
    genai.configure(api_key=GEMINI_API_KEY)
    model_name = DEFAULT_GEMINI_MODEL if model_override == 'DEFAULT' else model_override
    model = genai.GenerativeModel(model_name, system_instruction=system_instruction)
    resp = model.generate_content(user_prompt)
    return resp.text if hasattr(resp, 'text') else str(resp)
