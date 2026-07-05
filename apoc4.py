import gradio as gr

class BankFormChatbot:
    def __init__(self):
        self.form_data = {
            "name": "",
            "age": "",
            "address": "",
            # Add more form fields as needed
        }

    def start_chat(self):
        return "Hello! I'm here to help you fill out the bank form. What's your name?"

    def process_input(self, user_input):
        if "name" not in self.form_data:
            self.form_data["name"] = user_input
            return "Great! How old are you?"

        elif "age" not in self.form_data:
            self.form_data["age"] = user_input
            return "Thanks! Could you please provide your address?"

        elif "address" not in self.form_data:
            self.form_data["address"] = user_input
            return self.generate_summary()

        else:
            return "Form is already completed. If you need assistance with something else, let me know."

    def generate_summary(self):
        summary = "Here is a summary of the information you provided:\n"
        for field, value in self.form_data.items():
            summary += f"{field.capitalize()}: {value}\n"
        summary += "Is everything correct, or do you want to update any information?"
        return summary

# Create an instance of the BankFormChatbot class
bank_bot = BankFormChatbot()

# Define the Gradio Interface
iface = gr.Interface(
    fn=bank_bot.process_input,
    inputs="text",
    outputs="text",
    live=True,
    title="Bank Form Assistance Chatbot",
)

# Start the Gradio Interface
iface.launch(share=True)
