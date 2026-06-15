import os
import base64
import requests

class CelebrityDetector:

    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        self.api_url = "https://api.groq.com/openai/v1/chat/completions"
        self.model = "meta-llama/llama-4-scout-17b-16e-instruct"

    def identify(self , image_bytes):
        print("Starting celebrity identification process...")
        encoded_image = base64.b64encode(image_bytes).decode()

        headers = {
            "Authorization" : f"Bearer {self.api_key}",
            "Content-Type" : "application/json"
        }

        prompt = {
            "model": self.model,
            "messages": [
                {
                    "role": "user", 
                    "content": [
                        {
                            "type": "text",
                            "text": """You are a celebrity recognition expert AI. 
Identify the person in the image. If known, respond in this format:

- **Full Name**:
- **Profession**:
- **Nationality**:
- **Famous For**:
- **Top Achievements**:

If unknown, return "Unknown".
"""
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{encoded_image}"
                            }
                        }
                    ]
                }
            ],
            "temperature": 0.3,    
            "max_tokens": 1024     
        }


        response = requests.post(self.api_url, headers=headers, json=prompt)
        print(f"API Request: url={self.api_url} api_key_set={'yes' if bool(self.api_key) else 'no'}")
        print(f"API Response status: {response.status_code}")

        if response.status_code == 200:
            result = response.json()['choices'][0]['message']['content']
            print(f"API Response: {result}")
            name = self.extract_name(result)
            print(f"Identified Celebrity: {name}")
            return result, name

        print("Unknown response from API")
        try:
            print("API error body:", response.text)
        except Exception as exc:
            print("Failed to print error body:", exc)
        return "Unknown", ""


    def extract_name(self,content):
        for line in content.splitlines():
            if line.lower().startswith("- **full name**:"):
                return line.split(":")[1].strip()

        return "Unknown"    

