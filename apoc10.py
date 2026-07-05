import tkinter as tk
from tkinter import Label, Entry, Button
import speech_recognition as sr
import pyttsx3

# Initialize speech recognition and text-to-speech engines
recognizer = sr.Recognizer()
engine = pyttsx3.init()

class BankFormChatbot:
    def __init__(self):
        self.name = ""
        self.address = ""
        self.phone_number = ""
        self.email_address = ""

    def gather_user_info(self):
        # Greet the user
        self.speak("Hello! I'm here to help you fill out a bank form.")

        # Create a simple GUI window
        self.root = tk.Tk()
        self.root.title("Bank Form Assistance Chatbot")

        # Labels
        Label(self.root, text="Instructions: Click the buttons and speak your answers aloud.").grid(row=0, column=0, columnspan=2)

        # Entry fields and buttons
        self.create_input_field_with_button("Full Name:", 1)
        self.create_input_field_with_button("Address:", 2)
        self.create_input_field_with_button("Phone Number:", 3)
        self.create_input_field_with_button("Email Address:", 4)

        # Button to submit the form
        submit_button = Button(self.root, text="Submit", command=self.submit_form)
        submit_button.grid(row=5, column=0, columnspan=2)

        # Start the GUI loop
        self.root.mainloop()

    def create_input_field_with_button(self, label_text, row):
        Label(self.root, text=label_text).grid(row=row, column=0)
        entry = Entry(self.root)
        entry.grid(row=row, column=1)
        button = Button(self.root, text=f"Speak {label_text.split(':')[0]}", command=lambda: self.start_speech_recognition(entry))
        button.grid(row=row, column=2)

    def speak(self, text):
        engine.say(text)
        engine.runAndWait()

    def start_speech_recognition(self, entry):
        self.speak(f"Please speak your {entry.master.children['!label'].cget('text').split(':')[0]}")
        entry.delete(0, tk.END)  # Clear the entry field
        response = self.get_user_input()
        entry.insert(0, response)  # Insert the recognized text into the entry field

    def get_user_input(self):
        with sr.Microphone() as source:
            audio = recognizer.listen(source)

        try:
            response = recognizer.recognize_google(audio)
            print(f"User input: {response}")
            self.speak(f"You said: {response}")
            return response

        except sr.UnknownValueError:
            self.speak("I couldn't understand your response. Please try again.")
            return self.get_user_input()

        except sr.RequestError as e:
            self.speak(f"Could not request results from Google Speech Recognition service; {0}".format(e))
            return "Speech recognition service error."

    def submit_form(self):
        # Close the GUI window
        self.root.destroy()

# Main program flow
if __name__ == "__main__":
    bank_bot = BankFormChatbot()
    bank_bot.gather_user_info()

    # Process user information and fill out the form (to be implemented)
    print(f"Name: {bank_bot.name}")
    print(f"Address: {bank_bot.address}")
    print(f"Phone Number: {bank_bot.phone_number}")
    print(f"Email Address: {bank_bot.email_address}")
