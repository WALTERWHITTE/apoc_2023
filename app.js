const express = require('express');
const bodyParser = require('body-parser');
const { recognize } = require('speech-to-text');
const { speak } = require('text-to-speech');

const app = express();
const port = 3000;

app.use(bodyParser.urlencoded({ extended: true }));

// Mock the BankFormChatbot class
class BankFormChatbot {
    constructor() {
        this.name = "";
        this.email = "";
        this.mobile = "";
        this.formSubmitted = false;
    }

    askQuestion(question) {
        speak(question);
        return recognize();
    }

    getResponse() {
        return recognize();
    }
}

// Instantiate the chatbot
const bankBot = new BankFormChatbot();

app.get('/', (req, res) => {
    if (bankBot.formSubmitted) {
        res.sendFile(__dirname + '/thankyou.html');
    } else {
        const question = "Hello! What is your name?";
        bankBot.askQuestion(question)
            .then(response => {
                bankBot.name = response;
                res.render('form', { question });
            })
            .catch(err => {
                console.error(err);
                res.status(500).send('Internal Server Error');
            });
    }
});

app.post('/submit', (req, res) => {
    bankBot.email = req.body.email;

    const question = `Thanks, ${bankBot.name}! What is your mobile number?`;
    bankBot.askQuestion(question)
        .then(response => {
            bankBot.mobile = response;
            return bankBot.getResponse();
        })
        .then(confirmationResponse => {
            const confirmationQuestion = `Can I submit the form with the following details? Name: ${bankBot.name}, Email: ${bankBot.email}, Mobile: ${bankBot.mobile}`;
            bankBot.askQuestion(confirmationQuestion)
                .then(confirm => {
                    if (confirm.toLowerCase().includes('yes')) {
                        bankBot.formSubmitted = true;
                        res.json({ status: 'success' });
                    } else {
                        res.json({ status: 'cancelled' });
                    }
                })
                .catch(err => {
                    console.error(err);
                    res.status(500).send('Internal Server Error');
                });
        })
        .catch(err => {
            console.error(err);
            res.status(500).send('Internal Server Error');
        });
});

app.listen(port, () => {
    console.log(`Server is running on port ${port}`);
});
