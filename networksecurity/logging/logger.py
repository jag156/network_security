# Ye module aapko debug, info, warning, error, critical messages
# print karne me help karta hai
import logging

# Python me Operating System (OS) ke saath interact karne ke liye use hota hai.
# Is module se aap files, folders, paths, environment variables sab manage kar sakte ho.
import os

from datetime import datetime

# current date & time ke naam se ek unique log file ban jayegi.
LOG_FILE=f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"

# ye aapke log file ka full path create karta hai.
log_path=os.path.join(os.getcwd(),"logs",LOG_FILE)

os.makedirs(log_path,exist_ok=True)

LOG_FILE_PATH=os.path.join(log_path,LOG_FILE)

logging.basicConfig(
    filename=LOG_FILE_PATH,
    format="[%(asctime)s]%(lineno)d %(name)s -%(levelname)s - %(message)s",
    level=logging.INFO
)