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
        self.speak("Hi , i am here to help.")

        # Create a simple GUI window
        self.root = tk.Tk()
        self.root.title("Bank Form Assistance Chatbot")

        # Labels
        Label(self.root, text="Full Name:").grid(row=0, column=0)
        Label(self.root, text="Address:").grid(row=1, column=0)
        Label(self.root, text="Phone Number:").grid(row=2, column=0)
        Label(self.root, text="Email Address:").grid(row=3, column=0)

        # Entry fields
        self.name_entry = Entry(self.root)
        self.name_entry.grid(row=0, column=1)
        self.address_entry = Entry(self.root)
        self.address_entry.grid(row=1, column=1)
        self.phone_entry = Entry(self.root)
        self.phone_entry.grid(row=2, column=1)
        self.email_entry = Entry(self.root)
        self.email_entry.grid(row=3, column=1)

        # Button to submit the form
        submit_button = Button(self.root, text="Submit", command=self.submit_form)
        submit_button.grid(row=4, column=1)

        # Start the GUI loop
        self.root.mainloop()

    def speak(self, text):
        engine.say(text)
        engine.runAndWait()

    def submit_form(self):
        # Retrieve user input from the GUI
        self.name = self.name_entry.get()
        self.address = self.address_entry.get()
        self.phone_number = self.phone_entry.get()
        self.email_address = self.email_entry.get()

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
