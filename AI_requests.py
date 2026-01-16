from openai import OpenAI
from credits import GoogleGemma_bot_api, deepseek_bot_api, qwen_bot_api

BOTS = {1: {"name": "DeepSeek",
            "model": "tngtech/deepseek-r1t2-chimera:free",
            "api-key": deepseek_bot_api},
        2: {"name": "Google_Gemma",
            "model": "google/gemma-3n-e2b-it:free",
            "api-key": GoogleGemma_bot_api},
        3: {"name": "Qwen",
            "model": "qwen/qwen-2.5-vl-7b-instruct:free",
            "api-key": qwen_bot_api}}

def request_search(request_user, bot_id) -> str:
    bot_run = BOTS.get(bot_id)["api-key"]
    model_bot = BOTS.get(bot_id)["model"]

    try:
        client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=bot_run)
        completion = client.chat.completions.create(model=model_bot, messages=[{"role": "user", "content": request_user}])
        return completion.choices[0].message.content
    except Exception as e:
        return f"Ошибка: {e}. Повторите попытку"