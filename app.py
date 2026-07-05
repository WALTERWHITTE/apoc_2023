from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

class BankFormChatbot:
    def __init__(self):
        self.form_data = {
            "name": "",
            "age": "",
            "address": "",
            # Add more form fields as needed
        }

    def process_input(self, user_input):
        current_field = self.get_next_field()

        if current_field:
            self.form_data[current_field] = user_input
            return f"Thanks! Please provide your {current_field.capitalize()}."

        return "Form is already completed. If you need assistance with something else, let me know."

    def get_next_field(self):
        for field in ["name", "age", "address"]:
            if field not in self.form_data:
                return field
        return None

    def generate_summary(self):
        summary = "Here is a summary of the information you provided:\n"
        for field, value in self.form_data.items():
            summary += f"{field.capitalize()}: {value}\n"
        summary += "Is everything correct, or do you want to update any information?"
        return summary

bank_bot = BankFormChatbot()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process_input', methods=['POST'])
def process_input():
    user_input = request.form['user_input']
    response = bank_bot.process_input(user_input)
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True)

