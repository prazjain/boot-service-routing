# This files contains your custom actions which can be used to run
# custom Python code.
#
# See this guide on how to implement these action:
# https://rasa.com/docs/rasa/custom-actions


# This is a simple example for a custom action which utters "Hello World!"

# import bs4
# import requests
# from bs4 import BeautifulSoup
# from urllib.request import urlopen
# soup = bs4.BeautifulSoup(page,”html.parser”)

# def parsePrice():
#  url = 'https://finance.yahoo.com/quote/AAPL?p=AAPL&.tsrc=fin-srch'
#  page = urlopen(url)
#  price = soup.find('div',{'class': 'My(6px) Pos(r) smartphone_Mt(6px)'}).find('span').text
#  return price


from typing import Any, Text, Dict, List

from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

import bs4
import requests
from bs4 import BeautifulSoup
from urllib.request import urlopen
import requests
import pandas as pd
import csv
import os
import re

class ActionStockPrice(Action):

    def name(self) -> Text:
        return "action_stocksprice"

    def get_page(self, url) -> Text:
        page = urlopen(url)
        return page
    
    def get_page_proxy(self, url) -> Text:
        proxy = {'http' : 'http://proxy.test.com:8080', 'https': 'http://proxy.test.com:8080'}
        page = requests.get(url, proxy)
        return page.text

    def get_price_for_ticker(self, ticker) -> float:
        url = 'https://finance.yahoo.com/quote/' + ticker
        page = self.get_page(url)
        soup = bs4.BeautifulSoup(page,"html.parser")
        price = soup.find('div',{'class': 'My(6px) Pos(r) smartphone_Mt(6px)'}).find('span').text
        return price

    def lookupByExchange(self, key, exchange):
        '''
        This method looks up given key (compan name) in a particular exchange's listing
        and returns company symbol
        '''
        print(f"Current working dir: {os.getcwd()}")
        data = pd.read_csv("/app/actions/" +exchange)
        key_first_token = "\\b{}\\b".format(key.split()[0])
        key = "\\b{}\\b".format(key)
        res = data.query(
            'company_name.str.contains(@key, case=False) or company_name.str.contains(@key_first_token, case=False)')
        if (len(res) == 0):
            return ""
        return res["symbol"].iloc[0]


    def lookup(self, key):
        '''
        This method checks
        '''
        result = self.lookupByExchange(key, 'clean_nasdaq-listed.csv')
        if not result:
            result = self.lookupByExchange(key, 'clean_nyse-listed.csv')

        return result


    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        company = next(tracker.get_latest_entity_values('company'), None)
        ticker = next(tracker.get_latest_entity_values('ticker'), None)
        tick = ''
        if company is not None:
            tick = self.lookup(company)

        if ticker is not None:
            price = self.get_price_for_ticker (ticker)
            dispatcher.utter_message(text=f"Stock Price for {ticker} is {price}")
            company = None
            price = None
        else:
            if tick is not None:
                price = self.get_price_for_ticker (tick)
                dispatcher.utter_message(text=f"Stock Price for {company} ({tick}) is {price}")
            else:
                dispatcher.utter_message("Is it a company in real world? Please try another one.".format())

        return []
