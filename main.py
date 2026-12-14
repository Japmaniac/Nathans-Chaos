
import random

from kivy.app import App
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.core.window import Window


class NathansChaos(App):

    def build(self):
        self.title = "Nathan's Chaos"

        Window.clearcolor = (0.035, 0.035, 0.045, 1)

        self.suits = ["♠", "♥", "♦", "♣"]
        self.values = [
            "A", "2", "3", "4", "5", "6", "7",
            "8", "9", "10", "J", "Q", "K"
        ]

        self.deck = []
        self.last_card = None
        self.secret_card = None

        self.new_deck()

        root = BoxLayout(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(15)
        )

        title = Label(
            text="[b]NATHAN'S CHAOS[/b]",
            markup=True,
            font_size="30sp",
            color=(0.95, 0.72, 0.20, 1),
            size_hint_y=None,
            height=dp(65)
        )
        root.add_widget(title)

        subtitle = Label(
            text="THE ART OF CARD ILLUSION",
            font_size="13sp",
            color=(0.8, 0.8, 0.8, 1),
            size_hint_y=None,
            height=dp(30)
        )
        root.add_widget(subtitle)

        self.display = Label(
            text="YOUR DECK IS READY",
            font_size="24sp",
            color=(1, 1, 1, 1),
            halign="center"
        )
        root.add_widget(self.display)

        self.add_button(root, "SHUFFLE DECK", self.shuffle_deck)
        self.add_button(root, "REVEAL A CARD", self.reveal_card)
        self.add_button(root, "52-CARD DECK", self.show_deck)
        self.add_button(root, "PREDICTION ROUTINE", self.prediction)
        self.add_button(root, "SECRET MAGICIAN MENU", self.secret_menu)

        footer = Label(
            text="NATHAN'S CHAOS  •  VERSION 1.0",
            font_size="11sp",
            color=(0.65, 0.55, 0.3, 1),
            size_hint_y=None,
            height=dp(35)
        )
        root.add_widget(footer)

        return root

    def add_button(self, parent, text, action):
        button = Button(
            text=text,
            size_hint_y=None,
            height=dp(55),
            background_normal="",
            background_color=(0.65, 0.45, 0.08, 1),
            color=(1, 1, 1, 1),
            font_size="15sp"
        )
        button.bind(on_press=action)
        parent.add_widget(button)

    def new_deck(self):
        self.deck = [
            value + " " + suit
            for suit in self.suits
            for value in self.values
        ]

    def shuffle_deck(self, instance):
        random.shuffle(self.deck)
        self.last_card = None
        self.display.text = "DECK SHUFFLED!"

    def reveal_card(self, instance):
        if not self.deck:
            self.new_deck()

        self.last_card = self.deck.pop()
        self.display.text = "[b]" + self.last_card + "[/b]"
        self.display.markup = True

    def show_deck(self, instance):
        cards = "\n".join(self.deck)

        label = Label(
            text=cards if cards else "The deck is empty",
            font_size="14sp"
        )

        popup = Popup(
            title="YOUR 52-CARD DECK",
            content=label,
            size_hint=(0.85, 0.85)
        )
        popup.open()

    def prediction(self, instance):
        if self.secret_card:
            self.display.text = (
                "MY PREDICTION IS...\n\n"
                + self.secret_card
            )
        else:
            card = random.choice(self.deck)
            self.display.text = (
                "MY PREDICTION IS...\n\n"
                + card
            )

    def secret_menu(self, instance):
        layout = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(10)
        )

        message = Label(
            text="MAGICIAN'S SECRET CONTROL"
        )
        layout.add_widget(message)

        for value in self.values:
            for suit in self.suits:
                card = value + " " + suit

                button = Button(
                    text=card,
                    size_hint_y=None,
                    height=dp(40)
                )
                button.bind(
                    on_press=lambda btn, c=card:
                    self.set_secret_card(c)
                )
                layout.add_widget(button)

        popup = Popup(
            title="SECRET MAGICIAN MENU",
            content=layout,
            size_hint=(0.9, 0.9)
        )
        popup.open()

    def set_secret_card(self, card):
        self.secret_card = card
        self.display.text = "SECRET CARD SET"


if __name__ == "__main__":
    NathansChaos().run()
