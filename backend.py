from openai import OpenAI
import os

class Chatbot:
    def __init__(self):
        # Use OpenRouter's API endpoint and your OpenRouter API key
        self.client = OpenAI(
            api_key=os.getenv("OPENROUTER_API_KEY", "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"),
            base_url="https://openrouter.ai/api/v1"  # OpenRouter API endpoint
        )

    def get_response(self, user_input):
        try:
            response = self.client.chat.completions.create(
                model="deepseek/deepseek-r1",  # OpenRouter model format
                messages=[
                    {
                        "role": "user",
                        "content": user_input
                    }
                ],
                temperature=0.5,
                max_tokens=3000
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Error: {str(e)}"

if __name__ == "__main__":
    chatbot = Chatbot()
    print(chatbot.get_response(input()))