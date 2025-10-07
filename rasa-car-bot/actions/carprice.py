

from typing import Any, Text, Dict, List

from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

class ActionCarPrice(Action):

    def name(self) -> Text:
        return "carprice_enquiry_action"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        car = next(tracker.get_latest_entity_values('car'), None)
        if car is not None:
            dispatcher.utter_message(text=f'Car {car} is priced at $100,000')
        else:
            dispatcher.utter_message("Please give a car name")
        return []

