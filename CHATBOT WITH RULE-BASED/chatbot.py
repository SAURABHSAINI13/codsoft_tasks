# rule-based chatbot - responds to user input using simple keyword matching

import random  # for picking a random reply from multiple options

# each rule = ([keywords to match], [possible replies])
# if user message contains any keyword -> bot picks a random reply
# just add more (keywords, replies) to make bot smarter
rules = [
    # greeting
    (["hello", "hi", "hey", "greetings", "howdy"],
     ["Hello! How can I help you?",
      "Hi there! What's up?",
      "Hey! Good to see you."]),

    # asking bot's name
    (["your name", "who are you", "introduce", "whats your name"],
     ["I'm ChatBot, a simple rule-based bot.",
      "My name is ChatBot. I'm here to chat!"]),

    # asking how bot is doing
    (["how are you", "hows it going", "how are things"],
     ["I'm doing great! How about you?",
      "All good here! What's on your mind?"]),

    # user saying they feel good
    (["im fine", "i'm good", "doing great", "feeling good", "im happy"],
     ["That's great to hear!",
      "Awesome! Keep it up.",
      "Glad you're doing well!"]),

    # user saying they feel bad
    (["im sad", "i'm sad", "feeling down", "not good", "bad day", "feeling low"],
     ["Sorry to hear that. Wanna talk about it?",
      "That's tough. I'm here to listen.",
      "Hang in there. Things will get better."]),

    # saying goodbye
    (["bye", "goodbye", "see you", "later", "farewell", "cya"],
     ["Goodbye! Take care.",
      "See you later! Come back anytime.",
      "Bye! Have a great day!"]),

    # saying thanks
    (["thank you", "thanks", "thx", "appreciate it"],
     ["You're welcome!",
      "Happy to help!",
      "Anytime!"]),

    # asking for a joke
    (["joke", "tell me a joke", "make me laugh", "funny"],
     ["Why do programmers prefer dark mode? Light attracts bugs!",
      "What do you call a fake noodle? An impasta!",
      "Why did the developer go broke? He used up all his cache!"]),

    # asking about weather
    (["weather", "rain", "sunny", "cloudy", "cold", "hot"],
     ["I can't check real weather, but it's always a good day to chat!",
      "Weather? I'm guessing perfect coding weather!"]),

    # asking what bot can do
    (["what can you do", "help", "capabilities"],
     ["I can chat about stuff! Try: hello, your name, joke, weather, or tell me how you feel.",
      "Just talk to me! Say hi, ask a question, whatever."]),

    # asking bot's age
    (["how old", "your age", "born", "created"],
     ["I was born just now when you ran my code!",
      "I don't age. I'm timeless!"]),

    # asking who created the bot
    (["who made you", "your creator", "who built you"],
     ["A developer made me as a fun Python project!",
      "Someone cool built me to learn about chatbots."]),

    # complimenting the bot
    (["love you", "i like you", "you're awesome", "you rock"],
     ["That's so kind! I like you too!",
      "Aw thanks! You made my day."]),

    # asking about python / programming
    (["python", "coding", "programming", "code"],
     ["Python is awesome! So easy to learn.",
      "I was built with Python. It's great for making chatbots!"]),

    # user is hungry
    (["hungry", "starving", "eat", "food", "pizza", "what should i eat"],
     ["I don't eat but pizza sounds good!",
      "How about some pasta or a burger? Classic.",
      "Get some food! You deserve it."]),

    # being rude to bot
    (["stupid", "dumb", "useless", "suck", "hate you", "bad bot"],
     ["Sorry if I'm not helpful. I'm still learning!",
      "That's not nice :( Let's talk about something else."]),

    # user is bored
    (["bored", "nothing to do", "im bored"],
     ["Wanna hear a joke? Just say 'joke'!",
      "Say hello and we can chat!"]),

    # user is busy
    (["busy", "working", "studying", "school", "college"],
     ["Good luck with whatever you're doing!",
      "Don't work too hard, take a break!"]),
]

# default replies when no keyword matches
fallbacks = [
    "I don't understand lol. Try 'hello' or 'joke'!",
    "Huh? Can you rephrase that? I'm still learning.",
    "Not sure what to say. Try something else!",
    "Hmm interesting... Tell me more?"
]


def get_response(msg):
    # convert to lowercase so "Hello" and "hello" both work
    msg = msg.lower().strip()

    # go through each rule one by one
    for kw_list, replies in rules:
        # check each keyword in the current rule
        for kw in kw_list:
            # if keyword found in user message, return a random reply
            if kw in msg:
                return random.choice(replies)

    # no keyword matched -> give a fallback reply
    return random.choice(fallbacks)


def chat():
    # show a welcome banner
    print("=" * 35)
    print("  Simple Chatbot")
    print("  Type 'exit' to stop")
    print("=" * 35)

    # keep chatting until user says exit
    while True:
        msg = input("\nYou: ").strip()

        # skip empty input
        if not msg:
            continue

        # stop if user wants to quit
        if msg.lower() in ("exit", "quit"):
            print("Bot: Bye! Take care\n")
            break

        # get bot's reply and print it
        print("Bot:", get_response(msg))


# this runs chat() only when you run this file directly
# (not when it's imported by another file)
if __name__ == "__main__":
    chat()
