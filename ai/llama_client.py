# Handles Llama API requests
import requests
NVIDIA_API_KEY = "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"
NVIDIA_API_URL = "https://integrate.api.nvidia.com/v1/chat/completions"

class LlamaAPIClient:
    def __init__(self):
        self.api_key = NVIDIA_API_KEY
        self.api_url = NVIDIA_API_URL
    def make_request(self, prompt, max_tokens=2000):
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "meta/llama-3.1-8b-instruct",
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7,
            "top_p": 0.9,
            "max_tokens": max_tokens
        }
        try:
            response = requests.post(self.api_url, headers=headers, json=payload)
            response.raise_for_status()
            result = response.json()
            return result['choices'][0]['message']['content']
        except requests.exceptions.RequestException as e:
            return f"API Error: {str(e)}"
