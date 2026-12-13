from sniffer import run_sniffer
from processor import run_processor
from datetime import datetime, timezone
import os
from dotenv import load_dotenv
from google import genai
from discord import _discord_request , send_discord_dm


LOG_FILE_NAME = "log.txt"
PROCESSED_LOG_FILE_NAME= "processed_log.txt"
SNIFFER_DURATION = 30

def final_log_file(filename:str, window:str) -> None:
    with open(filename, "r", encoding = "utf-8") as final_logfile:
        body = final_logfile.read()
    with open(filename, "w", encoding = "utf-8") as final_logfile:
        final_logfile.write(f"{window} | {body}")




if __name__ == "__main__":
    start_time = datetime.now(timezone.utc).isoformat()

    run_sniffer(SNIFFER_DURATION)

    end_time = datetime.now(timezone.utc).isoformat()

    time_window = f"Time window:{start_time} : {end_time}"

    run_processor()

    final_log_file(PROCESSED_LOG_FILE_NAME, time_window)

    load_dotenv()

#GETTING API KEY
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("API key is missing from .env file")

    with open(PROCESSED_LOG_FILE_NAME, "r", encoding = "utf-8") as file:
        report_txt = file.read()

    prompt = f"""
    You are a network security analyst. I am providing a network traffic summary report captured over a time window of {SNIFFER_DURATION} seconds.
    Analyze the data, highlight anything notable or suspicious (such as ICMP, ARP, notable lines, or ports 22, 23, 3389, 4444), and provide a clear, concise security assessment.
    In plain english.The response should be less than 200 word so it can be sent to me in discord.
    If the traffic is good and nothing is suspicious then the response should be "None" exactly,
    other wise a short discord message to inform the user.

    Report:
    {report_txt}
    """
    api_key = os.getenv("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )

    print(response.text)

    bot_token = os.getenv("DISCORD_BOT_TOKEN")
    user_id = os.getenv("DISCORD_USER_ID")

    if response.text != "None":

        if not bot_token or not user_id:
            raise ValueError("Missing DISCORD_BOT_TOKEN or DISCORD_USER_ID in .env")

        try:
            send_discord_dm(
                f"**Network Security Report**\n{response.text}",
                bot_token,
                user_id,
            )
            print("Sent DM to Discord.")
        except Exception as e:
            print(f"Failed to send Discord DM: {e}")

    else:
        print("empty response: no DM sent")
