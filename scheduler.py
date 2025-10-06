import schedule
import time
from main import run_etl_pipeline

def job():
    run_etl_pipeline()
    # print("completed")


# run every day at 1 in the evening
schedule.every().day.at("01:00").do(job)

#check each minute
while True:
    schedule.run_pending()
    time.sleep(60)