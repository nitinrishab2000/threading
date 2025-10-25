import threading;
import requests;
from lxml import html;
import time;
import random;

class YahooFinancePriceWorker(threading.Thread):
    def __init__(self,symbol,**kwargs):
        super(YahooFinancePriceWorker,self).__init__(**kwargs)
        self._symbol = symbol
        base_url = 'https://finance.yahoo.com/quote/'
        self._url = f'{base_url}{self._symbol}'
        self.start()
    
    def run(self):
        time.sleep(20 * random.random())  # Sleep for a random time up to 20 seconds to avoid rate limiting
    
