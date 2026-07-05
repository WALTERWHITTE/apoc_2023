from flask import Flask, render_template, request, jsonify
import speech_recognition as sr
import pyttsx3

app = Flask(__name__)

# Initialize speech recognition and text-to-speech engines
recognizer = sr.Recognizer()
engine = pyttsx3.init()

class BankFormChatbot:
    def __init__(self):
        self.name = ""
        self.email = ""
        self.mobile = ""
        self.form_submitted = False

    def ask_question(self, question):
        self.speak(question)
        return self.get_user_input()

    def speak(self, text):
        engine.say(text)
        engine.runAndWait()

    def get_user_input(self):
        with sr.Microphone() as source:
            audio = recognizer.listen(source)

        try:
            response = recognizer.recognize_google(audio)
            print(f"User input: {response}")
            return response

        except sr.UnknownValueError:
            self.speak("I couldn't understand your response. Please try again.")
            return self.get_user_input()

        except sr.RequestError as e:
            self.speak(f"Could not request results from Google Speech Recognition service; {0}".format(e))
            return "Speech recognition service error."

# Instantiate the chatbot
bank_bot = BankFormChatbot()

@app.route('/')
def index():
    if bank_bot.form_submitted:
        return render_template('thankyou.html')
    else:
        question = "Hello! What is your name?"
        response = bank_bot.ask_question(question)
        bank_bot.name = response
        return render_template('form.html', question=question)

@app.route('/submit', methods=['POST'])
def submit():
    bank_bot.email = request.form['email']
    question = f"Thanks, {bank_bot.name}! What is your mobile number?"
    response = bank_bot.ask_question(question)
    bank_bot.mobile = response

    # Ask for confirmation
    confirmation_question = f"Can I submit the form with the following details? Name: {bank_bot.name}, Email: {bank_bot.email}, Mobile: {bank_bot.mobile}"
    confirmation_response = bank_bot.ask_question(confirmation_question)

    if "yes" in confirmation_response.lower():
        bank_bot.form_submitted = True
        return jsonify({'status': 'success'})
    else:
        return jsonify({'status': 'cancelled'})

if __name__ == '__main__':
    app.run(debug=True)
