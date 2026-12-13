from datetime import datetime, timezone
from scapy.all import *

LOG_FILE_NAME = "log.txt"
PROCESSED_LOG_FILE_NAME = "processed_log.txt"

 #seconds
def get_timestamp():
    return datetime.now(timezone.utc).isoformat()

def clear_log_file(filename: str) -> None:
    with open(filename, "w", encoding = "utf-8"):
        pass

def append_log_line(filename: str, log:str, counter: int) -> None:
    with open(filename , "a", encoding = "utf-8") as file:
        file.write(f"[{counter}] {log} | {get_timestamp()}\n")

def current_time() :
    return datetime.now(timezone.utc).isoformat(timespec="seconds")

def sniff_time(time):
    packets = sniff(timeout = time)
    amount = len(packets)
    return packets , amount

def run_sniffer(duration: int) -> None:
    packet , stop = sniff_time(duration)
    clear_log_file(LOG_FILE_NAME)
    for i in range(stop):
        append_log_line(LOG_FILE_NAME, packet[i].summary() , (i))
