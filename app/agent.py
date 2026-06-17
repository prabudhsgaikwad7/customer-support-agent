import os
from google import genai
from google.genai import types

# Use standard Gemini API Key to bypass Google Cloud requirements
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

class ShippingAgent:
    async def run(self, prompt: str) -> str:
        # Step 1: Classification
        classification_prompt = f"Classify this user query as either 'shipping' (rates, tracking, delivery, returns) or 'unrelated'. Reply with only that one word. Query: {prompt}"
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=classification_prompt
        )
        category = response.text.strip().lower()
        
        # Step 2: Routing
        if "shipping" in category:
            faq_prompt = f"You are a shipping company customer support agent. Answer this question accurately based on standard shipping rules: {prompt}"
            faq_response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=faq_prompt
            )
            return faq_response.text
        else:
            return "I am sorry, but I can only assist with shipping-related inquiries (rates, tracking, delivery, or returns). Is there a shipping question I can help you with?"

workflow = ShippingAgent()
