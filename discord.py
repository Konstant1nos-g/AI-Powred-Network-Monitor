import json
import urllib.request


def _discord_request(url: str, bot_token: str, payload: dict) -> dict:
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bot {bot_token}",
            "Content-Type": "application/json",
            "User-Agent": "NetworkMonitorBot/1.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


def send_discord_dm(message: str, bot_token: str, user_id: str) -> None:

    dm_channel = _discord_request(
        "https://discord.com/api/v10/users/@me/channels",
        bot_token,
        {"recipient_id": user_id},
    )
    channel_id = dm_channel["id"]

    _discord_request(
        f"https://discord.com/api/v10/channels/{channel_id}/messages",
        bot_token,
        {"content": message},
    )
