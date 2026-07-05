import openai
import gradio

class GenerativeAI:
    def __init__(self, api_key):
        openai.api_key = api_key

    def generate_response(self, user_input):
        # Use OpenAI's GPT-3.5 to generate a response
        prompt = f"User: {user_input}\nAI:"
        response = openai.Completion.create(
            engine="text-davinci-003",  # Choose the appropriate engine
            prompt=prompt,
            max_tokens=100
        )
        return response['choices'][0]['text']

# Example usage:
api_key = ""  # Replace with your OpenAI API key
ai_system = GenerativeAI(api_key)

user_input = "Hello, I'd like to apply for social security benefits."
response = ai_system.generate_response(user_input)
print(response)

user_input = "My name is John Doe."
response = ai_system.generate_response(user_input)
print(response)

user_input = "Please validate my information."
response = ai_system.generate_response(user_input)
print(response)

user_input = "I'm ready to submit my application."
response = ai_system.generate_response(user_input)
print(response)

# Corrected Gradio Interface code
demo = gradio.Interface(fn=ai_system.generate_response, inputs="text", outputs="text", title="Apoc ai")

demo.launch(share=True)
