# Huria Tahiry
# I want to let you know that I have used generate AI for ideas and responses. For example what is a good reply for this questions.

# what is a good reply to someone says I am sad, "I'm sorry to hear you're feeling sad. Would you like to talk about it?"
# I have npt used it for the code part

import re
import random


def main():


    print("Hello! I'm Eliza.")
    print("How are you feeling today?")

    # name
    name = get_name()
    if name:
        print(f"Hello {name}! Nice to meet you.")
    else:
        print("Hello! Nice to meet you.")

    # main convo
    while True:
        user_input = input("> ").lower().strip()

        if user_input == "bye":
            print("Goodbye! It was nice talking to you.")
            break

        response = generate_response(user_input, name)
        print(response)


def get_name():

    # if name was mentioned the name will appear
    print("What's your name?")
    name_input = input("> ").lower()

    # different possibilities
    patterns = [
        r"i am ([a-zA-Z]+)",
        r"my name is ([a-zA-Z]+)",
        r"i'm ([a-zA-Z]+)",
        r"^([a-zA-Z]+)$",
        r"([a-zA-Z]+) is my name",
    ]

    for pattern in patterns:
        match = re.search(pattern, name_input)
        if match:
            return match.group(1).capitalize()

    return None


def generate_response(user_input, name=None):

    # emotions
    emotion_response = respond_to_emotions(user_input)
    if emotion_response:
        return emotion_response

    # different words check
    status_response = respond_to_status(user_input)
    if status_response:
        return status_response

    # relationship
    relationship_response = respond_to_relationships(user_input)
    if relationship_response:
        return relationship_response

    # verb
    verb_response = respond_to_verbs(user_input)
    if verb_response:
        return verb_response

    # default
    return generate_default_response()


def respond_to_emotions(user_input):

    # different possibilities of emotions
    emotion_patterns = {
        r"\b(sad|sadness|saddened|depressed|unhappy)\b": "sad",
        r"\b(happy|happiness|joyful|joy|glad|pleased)\b": "happy",
        r"\b(silly|goofy|foolish|playful)\b": "silly",
        r"\b(angry|anger|mad|furious|annoyed)\b": "angry"
    }

    for pattern, emotion in emotion_patterns.items():
        if re.search(pattern, user_input):
            if emotion == "sad":
                return random.choice([
                    "I'm sorry to hear you're feeling sad. Would you like to talk about it?",
                    "It sounds like you're going through a tough time. What's making you feel sad?",
                    "I'm here for you. Sometimes talking about what's making us sad can help."
                ])
            elif emotion == "happy":
                return random.choice([
                    "That's wonderful! I'm glad you're feeling happy!",
                    "It's great to hear you're in a good mood! What's making you happy?",
                    "Happiness is contagious! Tell me more about what's making you feel good."
                ])
            elif emotion == "silly":
                return random.choice([
                    "Being silly can be so much fun! What's got you in a playful mood?",
                    "I love when people feel silly! It makes conversations more interesting.",
                    "Silliness is good for the soul! What's making you feel playful?"
                ])
            elif emotion == "angry":
                return random.choice([
                    "I sense you're feeling angry. Would you like to talk about what's bothering you?",
                    "Anger can be difficult to deal with. What's making you feel this way?",
                    "It sounds like you're frustrated. Want to discuss what's making you angry?"
                ])

    return None


def respond_to_status(user_input):

    status_patterns = {
        r"\b(ok|okay|alright|fine)\b": "ok",
        r"\b(good|great|excellent|wonderful|fantastic)\b": "good",
        r"\b(bad|terrible|awful|horrible)\b": "bad"
    }

    for pattern, status in status_patterns.items():
        if re.search(pattern, user_input):
            if status == "ok":
                return random.choice([
                    "Okay is better than bad, but not as good as good. What's going on?",
                    "Sometimes okay is just fine. Would you like to talk about anything?",
                    "Being okay is a start. Is there anything that would make you feel better?"
                ])
            elif status == "good":
                return random.choice([
                    "I'm glad to hear you're doing well!",
                    "That's great! What's making you feel good?",
                    "It's wonderful that you're feeling good today!"
                ])
            elif status == "bad":
                return random.choice([
                    "I'm sorry you're feeling bad. Would you like to talk about it?",
                    "That doesn't sound good. What's making you feel this way?",
                    "I'm here to listen if you want to share what's making you feel bad."
                ])

    return None


def respond_to_relationships(user_input):

    relationship_patterns = {
        r"\b(mother|mom|mum|mommy|mummy|Ma|Abay)\b": "mother",
        r"\b(father|dad|daddy|papa|Atay|Padar)\b": "father",
        r"\b(brother|bro|brotha)\b": "brother",
        r"\b(sister|sis|sista|Aghai)\b": "sister",
        r"\b(friend|buddy|pal|mate|Rafiq|Dost)\b": "friend"
    }

    for pattern, relation in relationship_patterns.items():
        match = re.search(pattern, user_input)
        if match:
            if relation == "mother":
                return random.choice([
                    "Tell me more about your mother.",
                    "How is your relationship with your mom?",
                    "Mothers play an important role in our lives. What would you like to share about yours?"
                ])
            elif relation == "father":
                return random.choice([
                    "What comes to mind when you think about your father?",
                    "How is your relationship with your dad?",
                    "Fathers can have a big influence on us. Would you like to talk about yours?"
                ])
            elif relation == "brother":
                return random.choice([
                    "Tell me about your brother.",
                    "What's your relationship with your brother like?",
                    "Brothers can be both friends and rivals. What's yours like?"
                ])
            elif relation == "sister":
                return random.choice([
                    "What's your sister like?",
                    "How is your relationship with your sister?",
                    "Sisters often share special bonds. Tell me about yours."
                ])
            elif relation == "friend":
                return random.choice([
                    "Friends are important. Tell me about your friend.",
                    "What makes this person a good friend?",
                    "How long have you been friends with this person?"
                ])

    return None


def respond_to_verbs(user_input):

    # words ending with 'ed'
    ed_verb_pattern = r"\b(\w+)d\b"
    matches = re.findall(ed_verb_pattern, user_input)

    if matches:
        # change to verb 1
        verb = matches[0]
        return random.choice([
            f"Why did you {verb}?",
            f"What made you {verb}?",
            f"How did you feel when you {verb}?",
            f"Tell me more about when you {verb}."
        ])

    return None


def generate_default_response():

    return random.choice([
        "That's interesting. Tell me more.",
        "I see. Can you elaborate on that?",
        "How does that make you feel?",
        "What do you think about that?",
        "Why do you say that?",
        "Could you tell me more about that?",
        "What else comes to mind when you think about that?"
    ])


if __name__ == "__main__":
    main()

