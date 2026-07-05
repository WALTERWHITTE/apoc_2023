import gradio as gr

class SimpleChatBot:
    def __init__(self):
        self.responses = {
            "hello": "Hi there! How can I help you?",
            "how are you": "I'm just a computer program, but thanks for asking!",
            "bye": "Goodbye! Have a great day.",
            # Add more predefined responses as needed
        }

    def generate_response(self, user_input):
        # Convert user input to lowercase for case-insensitive matching
        user_input = user_input.lower()

        # Check if the user input has a predefined response
        response = self.responses.get(user_input, "I'm sorry, I don't understand that.")

        return response

# Create an instance of the SimpleChatBot class
chatbot = SimpleChatBot()

# Define the Gradio Interface
iface = gr.Interface(fn=chatbot.generate_response, inputs="text", outputs="text", title="apoc ai")

# Launch the Gradio Interface
iface.launch(share=True)
