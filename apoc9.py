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
        Label(self.root, text="Instructions: Speak your answers aloud.").grid(row=0, column=0, columnspan=2)
        Label(self.root, text="Full Name:").grid(row=1, column=0)
        Label(self.root, text="Address:").grid(row=2, column=0)
        Label(self.root, text="Phone Number:").grid(row=3, column=0)
        Label(self.root, text="Email Address:").grid(row=4, column=0)

        # Entry fields
        self.name_entry = Entry(self.root)
        self.name_entry.grid(row=1, column=1)
        self.address_entry = Entry(self.root)
        self.address_entry.grid(row=2, column=1)
        self.phone_entry = Entry(self.root)
        self.phone_entry.grid(row=3, column=1)
        self.email_entry = Entry(self.root)
        self.email_entry.grid(row=4, column=1)

        # Button to start speech recognition
        start_button = Button(self.root, text="Start Speaking", command=self.start_speech_recognition)
        start_button.grid(row=5, column=0, columnspan=2)

        # Start the GUI loop
        self.root.mainloop()

    def speak(self, text):
        engine.say(text)
        engine.runAndWait()

    def start_speech_recognition(self):
        self.speak("Please speak your full name.")
        self.name = self.get_user_input()

        self.speak("Please speak your complete address.")
        self.address = self.get_user_input()

        self.speak("Please speak your phone number.")
        self.phone_number = self.get_user_input()

        self.speak("Please speak your email address.")
        self.email_address = self.get_user_input()

        # Close the GUI window
        self.root.destroy()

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

# Main program flow
if __name__ == "__main__":
    bank_bot = BankFormChatbot()
    bank_bot.gather_user_info()

    # Process user information and fill out the form (to be implemented)
    print(f"Name: {bank_bot.name}")
    print(f"Address: {bank_bot.address}")
    print(f"Phone Number: {bank_bot.phone_number}")
    print(f"Email Address: {bank_bot.email_address}")
