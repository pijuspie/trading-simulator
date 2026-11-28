import database
import stocks
from app import app
import threading
import time

database.initialize()
stocks.initialize()

def updater():
    # starts an infinite loop updating prices
    while True:
        stockManager = None
        try:
            stockManager = stocks.StockManager()
            stockManager.updatePrices() # updates prices
        except Exception as e:
            print("Failed to update stock prices:", e)
        finally:
            if stockManager is not None:
                stockManager.closeDB()
        time.sleep(60) # updates the prices every 60s

threading.Thread(target=updater, daemon=True).start() # background thread updating prices

app.run() # main thread handling HTTP requests