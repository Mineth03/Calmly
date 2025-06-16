from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
import random

class ActionGuidedBreathing(Action):
    def name(self):
        return "action_guided_breathing"

    def run(self, dispatcher, tracker, domain):
        message = (
            "Let's try a short breathing exercise:\n"
            "Inhale slowly... 1... 2... 3...\n"
            "Hold... 1... 2...\n"
            "Exhale slowly... 1... 2... 3...\n"
            "Repeat this a few times. You’ve got this."
        )
        dispatcher.utter_message(text=message)
        return []

class ActionAffirmation(Action):
    def name(self):
        return "action_affirmation"

    def run(self, dispatcher, tracker, domain):
        affirmations = [
            "You are strong, even if you don't feel it right now.",
            "You matter. Your feelings are valid.",
            "One small step is still progress. Keep going.",
        ]
        dispatcher.utter_message(text=random.choice(affirmations))
        return []

class ActionJournalingPrompt(Action):
    def name(self):
        return "action_journaling_prompt"

    def run(self, dispatcher, tracker, domain):
        prompts = [
            "Write about a time you overcame something difficult.",
            "What does a safe space look like to you?",
            "What’s one kind thing you can say to yourself today?"
        ]
        dispatcher.utter_message(text=f"Here's a journaling prompt: {random.choice(prompts)}")
        return []
