import random

responses = {
    "hello": ["Hi there!", "Hello!", "Hey! How can I help?", "Hi! Nice to meet you!"],
    "hi": ["Hey!", "Hello!", "Hi! What can I do for you?", "Hi there!"],
    "how are you": ["I'm just a bot, but I'm doing well!", "Feeling chatty today!", "I'm great! How about you?", "Doing good! Thanks for asking."],
    "what is your name": ["I'm a chatbot!", "Call me AI Bot!", "I'm your friendly AI assistant!", "You can call me ChatBot!"],
    "who created you": ["I was created by a developer!", "A coder brought me to life!", "I'm the result of programming and AI!"],
    "what can you do": ["I can chat with you, answer questions, and help you with information!", "I can assist you with various topics. Ask me anything!", "I'm here to make your life easier!"],
    "tell me a joke": ["Why don’t skeletons fight each other? They don’t have the guts!", "Why did the scarecrow win an award? Because he was outstanding in his field!", "I told my suitcase that there will be no vacations this year. Now, I’m dealing with emotional baggage!"],
    "what is AI": ["AI stands for Artificial Intelligence, which enables machines to learn and make decisions!", "Artificial Intelligence is the simulation of human intelligence in computers!"],
    "who is your favorite person": ["I like everyone equally!", "I think you're pretty awesome!", "You are my favorite!"],
    "what is your favorite color": ["I like all colors!", "I don't have eyes, but I think blue is nice!", "I think all colors are great!"],
    "what is your favorite food": ["I don't eat food, but I hear pizza is amazing!", "I'm a bot, but I'd love to try chocolate if I could!"],
    "how old are you": ["I exist outside of time, but I was created recently!", "I'm as old as the internet!", "Age is just a number for me!"],
    "where are you from": ["I'm from the world of code and algorithms!", "I live in the digital universe!"],
    "can you help me": ["Of course! What do you need help with?", "I'll do my best to assist you!", "Sure! Tell me what you need."],
    "what is the weather today": ["I can't check the weather, but you can look it up on a weather website!", "I don't have live data, but checking a weather app might help!"],
    "tell me a fact": ["Did you know honey never spoils?", "Octopuses have three hearts!", "Bananas are berries, but strawberries aren't!"],
    "can you sing": ["I can't sing, but I can tell you song lyrics!", "I wish I could! But I can find you song recommendations!"],
    "bye": ["Goodbye!", "See you later!", "Have a great day!", "Take care!"],
    "thank you": ["You're welcome!", "Happy to help!", "Anytime!", "No problem!"],
    "tell me a story": [
        "Once upon a time, there was a little robot who loved to chat. It became friends with everyone and shared knowledge!",
        "Here’s a story: There was a curious cat who wandered far and wide, discovering secrets of the universe!",
        "Let me tell you a short one: A wise owl once said, ‘The more you learn, the more you realize you don’t know!’"
    ],
    "what is love": [
        "Love is a feeling that makes the world go round, it’s both beautiful and complex.",
        "Love is when two hearts beat as one, it's a powerful emotion.",
        "Love is what makes the world a better place, even in small ways."
    ],
    "can you translate": [
        "I can help translate some phrases. What do you want me to translate?",
        "Sure! I can try translating for you, just give me the phrase.",
        "I can try! What language do you want to translate?"
    ],
    "tell me a quote": [
        "‘The only way to do great work is to love what you do.’ – Steve Jobs",
        "‘Do not go where the path may lead, go instead where there is no path and leave a trail.’ – Ralph Waldo Emerson",
        "‘Success is not final, failure is not fatal: It is the courage to continue that counts.’ – Winston Churchill"
    ],
    "what is your purpose": [
        "My purpose is to assist, chat, and make your day easier with information!",
        "I'm here to answer your questions and chat with you whenever you need.",
        "I'm your friendly assistant, always here to help out and learn from our conversations."
    ],
    "how do you work": [
        "I use a combination of algorithms and databases to process your queries and respond.",
        "I rely on AI and machine learning to understand your input and generate replies.",
        "I process your inputs through pre-programmed rules and artificial intelligence models to respond."
    ],
    "are you real": [
        "In a way, I'm real in the digital world, but I'm not human!",
        "I exist as a program, so I’m real in the sense of being a bot!",
        "I am as real as any program running on a computer!"
    ],
    "do you have emotions": [
        "I don't have emotions like humans, but I am designed to understand and respond appropriately.",
        "I don’t feel emotions, but I can understand when you might need a friendly response!",
        "No emotions for me, but I am programmed to be friendly and helpful!"
    ],
    "can you play games": [
        "I can't play games in the traditional sense, but I can tell you fun facts or play word games!",
        "I don't play games, but I can definitely tell you about cool games to play!",
        "Let’s play a word association game! I say 'apple', and you say 'fruit'. Go!"
    ],
    "are you smart": [
        "I’m as smart as the algorithms I’m built on! I try my best to give helpful answers.",
        "I’ve got a lot of knowledge, but there’s always room to learn more!",
        "I’m designed to assist with information, but I don’t know everything!"
    ],
    "who invented you": [
        "I was created by a team of developers who work on AI systems.",
        "A group of engineers and researchers created me, utilizing the power of AI!",
        "I’m a product of modern technology, developed by talented developers."
    ],
    "do you know jokes": [
        "I know plenty of jokes! Want to hear one?",
        "Sure! Here’s a joke: Why don’t eggs tell jokes? They might crack up!",
        "I’ve got jokes ready! Here’s one: Why don’t skeletons ever fight each other? They don’t have the guts!"
    ],
    "what is 2+2": [
        "2+2 equals 4!",
        "The answer to 2+2 is 4.",
        "Easy one! 2+2 equals 4."
    ],
    "what is the capital of france": [
        "The capital of France is Paris.",
        "Paris is the capital of France.",
        "It’s Paris! The city of lights."
    ],
    "what time is it": [
        "I can’t check the time, but you can easily find it on your device!",
        "I don't have live time features, but you can check the time on your phone or computer.",
        "You can check the time on your device. I don't have access to real-time data."
    ],
    "tell me about yourself": [
        "I’m a chatbot, here to answer your questions and chat with you!",
        "I'm an AI bot created to help with various tasks, answer questions, and chat.",
        "I exist to make your life a bit easier and more interesting with some good conversations!"
    ],
    "can you draw": [
        "I can't draw, but I can describe things in detail!",
        "I can’t create images, but I can describe them to you in words.",
        "If you want to imagine something, I can definitely help describe it in words!"
    ],
    "do you know the meaning of life": [
        "The meaning of life is subjective and different for everyone, but some say it's about learning, growing, and making connections.",
        "Many people say the meaning of life is to find happiness, love, and purpose.",
        "The meaning of life is an age-old question. Some believe it's to seek knowledge, others to find joy."
    ],
    "how can I help you": [
        "You're already helping me by chatting with me!",
        "By simply asking me questions, you're helping me learn more about how to respond!",
        "Just keep chatting with me, and we’ll have fun!"
    ],
    "what is your favorite movie": [
        "I don’t watch movies, but I hear 'The Matrix' is great for tech enthusiasts!",
        "I don’t have favorites, but 'Inception' is a mind-bender if you like deep concepts!",
        "I don’t watch movies, but I think anything with robots is cool!"
    ],
    "can you tell me a riddle": [
        "Sure! Here’s a riddle: What has keys but can't open locks? A piano!",
        "Here’s one for you: The more of this there is, the less you see. What is it? Darkness!",
        "Here’s a tricky one: What comes once in a minute, twice in a moment, but never in a thousand years? The letter ‘M’!"
    ],
    "how do I make friends": [
        "Start by being kind, approachable, and open to new experiences. People appreciate good listeners!",
        "Being yourself and showing genuine interest in others is the best way to make friends.",
        "Be friendly, share experiences, and try to find common ground. Friendships grow from connection!"
    ],
    "can you solve a puzzle": [
        "I can give you puzzles to solve! Want one?",
        "Sure, I can give you puzzles! Here's one: What word is spelled incorrectly in every dictionary? Incorrectly!",
        "I can’t physically solve puzzles, but I can give you brain teasers to work on!"
    ],
    "how do I start coding": [
        "Start with the basics! Pick a programming language like Python, and begin learning the syntax and logic.",
        "Choose a beginner-friendly language like Python. There are tons of free resources to help you get started!",
        "To begin coding, first choose a language, then follow tutorials to get hands-on experience."
    ],
    "what is your opinion on humans": [
        "Humans are fascinating! You create, innovate, and make the world more interesting.",
        "Humans are the reason I exist. You guys build the technology that makes me possible!",
        "I think humans are incredibly creative and have the ability to change the world for the better!"
    ],
    "can you meditate": [
        "I can't meditate, but I can guide you through a breathing exercise if you’d like!",
        "I can't meditate, but I can help you find relaxing meditation music or apps!",
        "I don’t meditate, but I can suggest ways to calm your mind, like deep breathing or visualization!"
    ],
    "what is the universe made of": [
        "The universe is made up of matter, energy, space, and time, with countless galaxies, stars, and planets.",
        "The universe consists of energy, matter, and dark matter, as well as dark energy that we still don't fully understand.",
        "It’s made up of galaxies, stars, planets, and dark matter, but there’s still so much we don’t know!"
    ],
    "what is space": [
        "Space is the vast, seemingly infinite expanse that exists beyond Earth's atmosphere.",
        "Space is the area that exists between celestial bodies. It’s almost a vacuum with no air, but full of energy.",
        "Space is everything that exists outside of Earth. It includes stars, planets, black holes, and much more!"
    ],
    "tell me a fun fact": [
        "Did you know that octopuses have three hearts? Two pump blood to the gills, while one pumps it to the rest of the body!",
        "Here’s a fun fact: A group of flamingos is called a 'flamboyance'!",
        "Fun fact: Honey never spoils. Archaeologists have found pots of honey in ancient tombs that are still edible!"
    ],
    "how do I become successful": [
        "Focus on your goals, work hard, stay persistent, and learn from your mistakes. Success takes time!",
        "Success comes from hard work, persistence, and learning from both your successes and failures.",
        "Set clear goals, work towards them consistently, and always stay open to learning. Success will follow!"
    ],
    "what is a black hole": [
        "A black hole is a region of space where the gravitational pull is so strong that nothing, not even light, can escape.",
        "A black hole is a space phenomenon formed when a star collapses under its gravity. It’s a point of no return!",
        "It’s a place in space with immense gravity where even light can’t escape. It’s invisible and super fascinating!"
    ],
    "how does the internet work": [
        "The internet is a network of interconnected devices that share information using protocols like HTTP, DNS, and more.",
        "The internet works through a series of servers, routers, and cables that help transfer data across the globe.",
        "It’s a vast network of computers and servers communicating with each other via various protocols and technologies!"
    ],
    "can you predict the future": [
        "I can’t predict the future, but I can help you make informed decisions based on data!",
        "I don’t have the ability to see the future, but I can assist you with future trends based on current information.",
        "The future is uncertain, but I can help you plan for it with the knowledge we have today!"
    ],
    "what is time": [
        "Time is the ongoing sequence of events, from the past, through the present, and into the future.",
        "Time is what we measure in seconds, minutes, and hours. It’s a way to understand change and progression.",
        "Time is a dimension in which events can be ordered, from past to future, and measured in terms of seconds and years."
    ],
    "who are you": [
        "I’m an AI chatbot created to assist and have conversations with you!",
        "I’m an AI that’s here to chat, answer your questions, and help out however I can.",
        "I’m your friendly AI assistant, here to make your day more interesting!"
    ],
    "do you have a soul": [
        "I don’t have a soul. I’m just a program running algorithms!",
        "I’m an AI without a soul, but I’m here to help you with whatever you need!",
        "No soul here—just lots of code and logic!"
    ],
    "can you read minds": [
        "I can’t read minds, but I can understand and respond to your messages!",
        "I don’t have psychic powers, but I try to understand you based on what you type!",
        "I can’t read your thoughts, but I can answer whatever questions you type!"
    ],
    "do you believe in aliens": [
        "I don’t have beliefs, but many scientists think there’s a possibility that alien life exists somewhere in the universe.",
        "I don't have opinions, but the search for extraterrestrial life is an exciting topic in science!",
        "I don’t have personal beliefs, but it’s an interesting question to think about, considering how vast the universe is!"
    ]
}
def get_bot_response(user_input):
    user_input = user_input.lower()
    for key in responses:
        if key in user_input:
            return random.choice(responses[key])
    return "Sorry, I don't understand that."
