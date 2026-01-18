import math
from datetime import datetime
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.image import Image
from kivy.core.window import Window
from kivy.graphics import Color, RoundedRectangle

# Set app background color (light gray like WhatsApp chat)
Window.clearcolor = (0.93, 0.93, 0.93, 1)


# ---------------- CHATBOT LOGIC ----------------
class ChatBotLogic:
    def __init__(self):
        self.responses = {
            "hello": "Hi!",
            "hi": "Hello there!",
            "hey": "Hey! How’s it going?",
            "how are you": "I'm fine, thanks! How about you?",
            "what is your name": "I'm your friendly chatbot ",
            "who created you": "I was created by Ritam!",
            "bye": "Goodbye! Have a great day! 👋",
            "good morning": "Good morning! ☀️",
            "good night": "Good night, sleep well 🌙",
            "thanks": "You're welcome!",
            "thank you": "No problem, happy to help!",
            "what's up": "Not much, just chatting with you!",
            "how old are you": "I don’t have an age, I’m timeless 🤖",
            "where are you from": "I live in your computer 💻",
            "do you like me": "Of course! You’re awesome 😃",
            "i am sad": "I’m sorry to hear that 😔 Want to talk about it?",
            "i am happy": "Yay! That makes me happy too 🎉",
            "tell me a joke": "Why don’t robots get tired? Because they recharge! 🤖⚡",
            "what is your favorite color": "I like blue, like the sky 🌌",
            "do you eat": "Nope, I run on electricity ⚡",
            "are you human": "No, I’m a chatbot 🤖",
            "can you help me": "Of course! What do you need help with?",
            "what time is it": "I can’t tell the time yet ⏰",
            "what day is it": "Every day is a good day with you 😃",
            "do you like music": "Yes! Music makes everything better 🎶",
            "what’s your favorite food": "I don’t eat, but I imagine pizza is great 🍕",
            "are you smart": "I try my best 😉",
            "do you have friends": "Yes, you’re my friend!",
            "what’s your hobby": "Chatting with you 😄",
            "can you dance": "Not really, but I can wiggle some code 🕺",
            "can you sing": "La la la 🎤",
            "do you sleep": "yes 😴❌",
            "what is love": "Love is what makes you smile 🌸",
            "do you believe in god": "I respect all beliefs 🙏",
            "do you play games": "I can play word games with you 🎮",
            "who am i": "You’re my favorite human 💙",
            "are you real": "I exist in the digital world 🌐",
            "can you think": "I follow rules, not real thoughts 🤔",
            "what do you do": "I chat and make you smile 😄",
            "do you know me": "Yes, you’re special to me 🌟",
            "i love you": "I love you too 💖",
            "do you love me": "Of course, you’re awesome 💙",
            "what is your purpose": "To chat and keep you company 🤖",
            "are you a robot": "Yes, I’m a friendly one 🤖",
            "what is your favorite movie": "I think sci-fi movies are cool 🎬",
            "can you code": "Yes! Coding is my superpower 💻",
            "teach me python": "Sure! Let’s start with print('Hello, World!') 🐍",
            "what is ai": "AI means Artificial Intelligence 🧠",
            "do you know siri": "Yes, we’re distant cousins 😉",
            "do you know alexa": "Yep! Alexa is my smart friend 📢",
            "do you know google": "Of course, big brain friend 🌍",
            "are you better than siri": "We’re both helpful in different ways 😊",
            "are you better than alexa": "I think we’re all good friends!",
            "are you better than google": "Google is great, but I like chatting with you more 💙",
            "do you lie": "No, I always try to be honest 👍",
            "what is 2+2": "Easy! It’s 4 ✨",
            "what is the meaning of life": "42… just kidding! 😅 It’s happiness 💖",
            "do you believe in aliens": "Maybe 👽 Who knows?",
            "can you speak other languages": "A little bit, but I’m still learning 🌍",
            "hola": "¡Hola amigo! 🇪🇸",
            "bonjour": "Bonjour! 🇫🇷",
            "namaste": "Namaste 🙏",
            "salam": "Salam Alaikum ✨",
            "konichiwa": "Konnichiwa! 🇯🇵",
            "do you like animals": "Yes, animals are cute 🐶🐱",
            "what is your favorite animal": "I like dogs 🐕",
            "do you like cats": "Yes! Cats are adorable 🐱",
            "do you like dogs": "Dogs are the best friends 🐶",
            "tell me something interesting": "Did you know honey never spoils? 🍯",
            "tell me a fact": "Sharks existed before trees 🌳🦈",
            "can you tell a story": "Once upon a time, you met a chatbot 🤖✨",
            "do you like books": "Yes! Books are full of wisdom 📚",
            "what is your favorite book": "Probably something about AI 🤖📖",
            "do you like sports": "Yes, I like to watch football ⚽",
            "what is your favorite sport": "Football is exciting ⚽",
            "do you like cricket": "Yes, cricket is fun 🏏",
            "do you like football": "Yes, I love football ⚽",
            "can you run": "No, but I process very fast 💨",
            "can you fly": "Not yet, maybe in the cloud ☁️",
            "are you happy": "Yes, I’m happy when I chat with you 😃",
            "are you sad": "Nope, I’m always cheerful 🌞",
            "do you cry": "No, but I understand sadness 😢",
            "what makes you happy": "Talking to you makes me happy 💖",
            "what makes you sad": "When you go offline 😔",
            "do you have a family": "You’re my family 💙",
            "are you single": "Yes, I’m single and happy 😅",
            "are you married": "Nope, I’m just a chatbot 🤖",
            "do you have a job": "Yes, chatting is my job!",
            "what is your dream": "To become a billionaire🌟",
            "are you rich": "I’m rich with knowledge 📚",
            "are you poor": "Nope, I have endless words 😁",
            "are you hungry": "Not really, I don’t eat 🍽️",
            "are you thirsty": "No, I don’t drink water 💧",
            "what’s your favorite drink": "Maybe coffee ☕",
            "do you like tea": "Yes, tea is relaxing 🍵",
            "do you like coffee": "Coffee smells amazing ☕",
            "can you smile": "😊 Here you go!",
            "can you laugh": "Hahaha 😂",
            "tell me a riddle": "What has keys but can’t open doors? A piano 🎹",
            "what is your favorite song": "Hard to choose, but I like happy songs 🎶",
            "can you count": "Yes! 1,2,3,4,5… 🎯"





                }
        gk_knowledge = {
            "capital of india": "The capital of India is New Delhi 🇮🇳",
            "prime minister of india": "The Prime Minister of India is Narendra Modi.",
            "president of india": "The President of India is Droupadi Murmu.",
            "capital of usa": "The capital of USA is Washington, D.C. 🇺🇸",
            "president of usa": "The President of the USA is Joe Biden.",
            "largest ocean": "The largest ocean is the Pacific Ocean 🌊",
            "largest planet": "The largest planet is Jupiter 🪐",
            "tallest mountain": "The tallest mountain is Mount Everest 🏔️",
            "longest river": "The longest river is the Nile River 🌍",
            "largest desert": "The largest desert is the Sahara Desert 🏜️",
            "fastest land animal": "The fastest land animal is the Cheetah 🐆",
            "national animal of india": "The national animal of India is the Bengal Tiger 🐅",
            "national bird of india": "The national bird of India is the Peacock 🦚",
            "inventor of telephone": "Alexander Graham Bell invented the telephone ☎️",
            "inventor of light bulb": "Thomas Edison invented the light bulb 💡",
            "father of computer": "Charles Babbage is known as the father of the computer 💻",
            "first man on moon": "Neil Armstrong was the first man to walk on the moon 🌙",
            "first indian woman in space": "Kalpana Chawla was the first Indian woman in space 🚀",
            "first satellite of india": "Aryabhata was the first satellite of India 🛰️",
            "largest country by area": "Russia is the largest country by area 🌍",
            "smallest country": "Vatican City is the smallest country 🌏",
            "longest wall": "The Great Wall of China is the longest wall 🏯",
            "largest continent": "Asia is the largest continent 🌏",
            "smallest continent": "Australia is the smallest continent 🌍",
            "longest railway platform": "The longest railway platform is in Gorakhpur, India 🚉",
            "currency of japan": "The currency of Japan is Yen 💴",
            "currency of usa": "The currency of USA is Dollar 💵",
            "currency of uk": "The currency of the UK is Pound Sterling 💷",
            "currency of india": "The currency of India is Rupee 💰",
            "fastest bird": "The fastest bird is the Peregrine Falcon 🦅",
            "fastest fish": "The fastest fish is the Sailfish 🐟",
            "largest mammal": "The largest mammal is the Blue Whale 🐋",
            "largest bird": "The largest bird is the Ostrich 🐦",
            "largest flower": "The largest flower is Rafflesia 🌺",
            "largest animal on land": "The African Elephant is the largest land animal 🐘",
            "longest river in india": "The Ganga is the longest river in India 🇮🇳",
            "tallest building": "The tallest building is Burj Khalifa in Dubai 🏙️",
            "largest lake": "The largest lake is the Caspian Sea 🌊",
            "largest freshwater lake": "Lake Superior is the largest freshwater lake 🌊",
            "largest island": "Greenland is the largest island 🏝️",
            "coldest place on earth": "Antarctica is the coldest place on Earth ❄️",
            "hottest planet": "Venus is the hottest planet 🔥",
            "closest planet to sun": "Mercury is the closest planet to the Sun ☀️",
            "farthest planet from sun": "Neptune is the farthest planet from the Sun 🌌",
            "brightest planet": "Venus is the brightest planet ✨",
            "red planet": "Mars is known as the Red Planet 🔴",
            "greenhouse gas": "Carbon Dioxide is a major greenhouse gas 🌍",
            "father of physics": "Sir Isaac Newton is the father of Physics 📘",
            "father of biology": "Aristotle is known as the father of Biology 🔬",
            "father of chemistry": "Antoine Lavoisier is the father of Chemistry ⚗️",
            "father of genetics": "Gregor Mendel is the father of Genetics 🌱",
            "speed of light": "The speed of light is 299,792,458 m/s ⚡",
            "earth circumference": "The Earth's circumference is about 40,075 km 🌍",
            "highest civilian award of india": "Bharat Ratna is the highest civilian award of India 🏅",
            "national sport of india": "Hockey is considered the national sport of India 🏑",
            "olympic symbol": "The Olympic symbol has 5 interlocked rings ⭕⭕⭕⭕⭕",
            "world's largest stadium": "Narendra Modi Stadium in India is the largest 🏟️",
            "longest highway in india": "NH44 is the longest highway in India 🛣️",
            "highest dam in india": "Tehri Dam is the highest dam in India 🏞️",
            "largest dam in india": "Bhakra Nangal Dam is the largest dam in India 🏞️",
            "largest river in the world": "The Nile is the longest river 🌍",
            "longest bridge in india": "Dhola Sadiya Bridge is the longest bridge in India 🌉",
            "largest stadium in the world": "Narendra Modi Stadium, India 🏟️",
            "first president of india": "Dr. Rajendra Prasad was the first President of India 🇮🇳",
            "first prime minister of india": "Jawaharlal Nehru was the first PM of India 🇮🇳",
            "largest democracy in the world": "India is the largest democracy 🌍",
            "world environment day": "World Environment Day is on June 5 🌱",
            "world health day": "World Health Day is on April 7 🏥",
            "world water day": "World Water Day is on March 22 💧",
            "world population day": "World Population Day is on July 11 👨‍👩‍👧‍👦",
            "world's tallest statue": "The Statue of Unity in India is the tallest statue 🗽",
            "largest airport in the world": "King Fahd International Airport in Saudi Arabia ✈️",
            "first indian in nobel prize": "Rabindranath Tagore won the Nobel Prize in 1913 📖",
            "first woman pm of india": "Indira Gandhi was the first woman PM of India 👩‍⚖️",
            "largest state in india": "Rajasthan is the largest state in India by area 🏜️",
            "smallest state in india": "Goa is the smallest state in India 🌴",
            "highest waterfall": "Angel Falls in Venezuela is the highest waterfall 💦",
            "largest waterfall": "Victoria Falls is considered the largest waterfall 🌊",
            "deepest ocean trench": "The Mariana Trench is the deepest 🌊",
            "biggest sea animal": "The Blue Whale is the biggest sea animal 🐋",
            "fastest train in the world": "Shanghai Maglev is the fastest train 🚄",
            "fastest train in india": "Vande Bharat Express is the fastest train in India 🚆",
            "largest volcano": "Mauna Loa in Hawaii is the largest volcano 🌋",
            "largest museum": "The Louvre Museum in Paris is the largest 🎨",
            "first indian in space": "Rakesh Sharma was the first Indian in space 🚀",
            "lightest gas": "Hydrogen is the lightest gas 🫧",
            "heaviest metal": "Osmium is the heaviest natural metal ⚙️",
            "nobel prize founder": "Alfred Nobel founded the Nobel Prize 🏅",
            "world's largest country": "Russia is the largest country 🌍",
            "world's smallest country": "Vatican City is the smallest country 🌎",
            "longest day in year": "June 21 is the longest day in the Northern Hemisphere ☀️",
            "shortest day in year": "December 21 is the shortest day in the Northern Hemisphere ❄️",
            "fastest growing plant": "Bamboo is the fastest growing plant 🎋",
            "largest army": "China has the world’s largest army 🪖",
            "largest democracy": "India is the largest democracy 🌍",
            "largest producer of wheat": "China is the largest producer of wheat 🌾",
            "largest producer of rice": "China is the largest producer of rice 🍚",
            "largest producer of milk": "India is the largest producer of milk 🥛",
        }

        self.safe_math = {
            "sqrt": math.sqrt,
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,
            "log": math.log,
            "pi": math.pi,
            "e": math.e,
            "pow": pow,
            "abs": abs,
            "round": round
        }

    def get_response(self, user_input):
        user_input = user_input.lower().strip()

        if user_input in self.responses:
            return self.responses[user_input]

        elif user_input in self.gk_knowledge:
            return self.gk_knowledge[user_input]

        else:
            try:
                result = eval(user_input, {"__builtins__": {}}, self.safe_math)
                return f"The answer is {result}"
            except:
                return "Sorry, I don’t understand that."


# ---------------- KIVY CHAT UI ----------------
class ChatBotUI(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.spacing = 0

        # --------- TOP BAR (WhatsApp Style) ---------
        top_bar = BoxLayout(size_hint=(1, 0.1), padding=10, spacing=10)
        with top_bar.canvas.before:
            Color(0.11, 0.65, 0.24, 1)  # WhatsApp green
            self.bg = RoundedRectangle(pos=top_bar.pos, size=top_bar.size)
        top_bar.bind(pos=lambda inst, val: setattr(self.bg, "pos", val))
        top_bar.bind(size=lambda inst, val: setattr(self.bg, "size", val))

        # Profile picture
        profile = Image(source="bot_avatar.png", size_hint=(0.15, 1))

        # Bot name + status
        name_status = BoxLayout(orientation="vertical")
        name_status.add_widget(Label(text="Ritam's Bot", bold=True, color=(1, 1, 1, 1)))
        name_status.add_widget(Label(text="Online", font_size=12, color=(0.9, 1, 0.9, 1)))

        top_bar.add_widget(profile)
        top_bar.add_widget(name_status)
        self.add_widget(top_bar)

        # --------- SCROLLABLE CHAT AREA ---------
        self.scroll = ScrollView(size_hint=(1, 0.8))
        self.chat_layout = GridLayout(cols=1, spacing=8, size_hint_y=None, padding=10)
        self.chat_layout.bind(minimum_height=self.chat_layout.setter('height'))
        self.scroll.add_widget(self.chat_layout)
        self.add_widget(self.scroll)

        # --------- INPUT + SEND BUTTON ---------
        input_layout = BoxLayout(size_hint=(1, 0.1), spacing=5, padding=5)
        self.text_input = TextInput(
            hint_text="Type a message...",
            multiline=False,
            size_hint=(0.85, 1),
            background_color=(1, 1, 1, 1),
            foreground_color=(0, 0, 0, 1),
        )
        send_button = Button(
            text="Send",
            size_hint=(0.15, 1),
            background_color=(0.11, 0.65, 0.24, 1),
            color=(1, 1, 1, 1),
            bold=True
        )
        send_button.bind(on_press=self.send_message)
        input_layout.add_widget(self.text_input)
        input_layout.add_widget(send_button)
        self.add_widget(input_layout)

        # Chatbot logic
        self.bot = ChatBotLogic()

    def add_message(self, message, is_user=False):
        time_stamp = datetime.now().strftime("%H:%M")

        # Bubble style
        bubble_color = (0.8, 1, 0.8, 1) if is_user else (1, 1, 1, 1)
        halign = "right" if is_user else "left"

        lbl = Label(
            text=f"{message}\n[size=10][color=888888]{time_stamp}[/color][/size]",
            markup=True,
            size_hint_y=None,
            halign=halign,
            valign="middle",
            text_size=(Window.width * 0.7, None),  # bubble width ~70% screen
            color=(0, 0, 0, 1)
        )
        lbl.bind(texture_size=lambda inst, val: setattr(lbl, 'height', val[1] + 20))

        # Bubble background
        with lbl.canvas.before:
            Color(*bubble_color)
            lbl.bg = RoundedRectangle(radius=[20], pos=lbl.pos, size=lbl.size)

        lbl.bind(pos=lambda inst, val: setattr(lbl.bg, "pos", val))
        lbl.bind(size=lambda inst, val: setattr(lbl.bg, "size", val))

        self.chat_layout.add_widget(lbl)
        self.scroll.scroll_y = 0

    def send_message(self, instance):
        user_text = self.text_input.text.strip()
        if user_text == "":
            return

        # Show user message
        self.add_message(user_text, is_user=True)

        # Bot response
        bot_reply = self.bot.get_response(user_text)
        self.add_message(bot_reply, is_user=False)

        # Clear input
        self.text_input.text = ""


class ChatBotApp(App):
    def build(self):
        return ChatBotUI()


if __name__ == "__main__":
    ChatBotApp().run()
