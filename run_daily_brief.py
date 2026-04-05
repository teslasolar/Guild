import logging
import os
import requests
import sys

# other existing code...

# Webhook posting
try:
    if DISCORD_WEBHOOK_URL:
        # Code to send message to Discord webhook
        response = requests.post(DISCORD_WEBHOOK_URL, json=data)
        response.raise_for_status()
    else:
        logging.warning('DISCORD_WEBHOOK_URL is empty, skipping Discord posting.')
except Exception as e:
    logging.warning(f'An error occurred while posting to Discord: {e}')
    # Do not exit with code 1, just print a warning and continue

# other existing code...