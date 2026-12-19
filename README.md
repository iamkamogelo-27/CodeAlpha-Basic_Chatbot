# CodeAlpha Chatbot

A rule-based chatbot written in Python for my CodeAlpha Python Programming Internship (Task 4).

## Features
- Asks you to name the bot, then asks for your name
- Understands several phrases for each topic (for example "hello", "hi" and "hey")
- Replies to greetings, "how are you" and "i am fine"
- Answers "what is your name" and "what is my name"
- Tells jokes
- Picks replies at random so conversations feel less repetitive
- Type `help` to see every phrase it understands
- Type `bye` (or `quit`, `stop`, `leave`, `exit`) to end the chat
- Ignores capital letters, extra spaces and punctuation such as `?` and `!`
- Replies "Sorry, I don't understand" and points to `help` for anything else

## How to run
```
python chatbot.py
```

## Example
```
Bot: Give me a name... Pixel
Pixel: What is your name? Kamo
Pixel: Nice to meet you, Kamo! Start by greeting me, or type help.
Kamo: Hello!
Pixel: Hey there, nice to see you!
Kamo: how are you?
Pixel: I'm fine, thanks! How are you?
Kamo: tell me a joke
Pixel: Why do programmers prefer dark mode? Because light attracts bugs.
Kamo: bye
Pixel: Goodbye, see you soon!
```

## Concepts used
Functions with parameters and return values, dictionaries of lists, `if / elif / else`, `while` loops with `break`, f-strings, string methods (`lower`, `strip`, `replace`, `join`), and the `random` module.
