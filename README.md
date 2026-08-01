# PingCraft

Discord bot that pings a role when your Minecraft server comes online/offline, and shows live stats with a `/stats` command.

Built this so I'd stop getting asked "is the server up?" 😅

## Features
- Pings a role when the server turns on or off
- Tracks how long each session lasted
- Tracks who was online during that session
- `/stats` command shows player count, version, ping, online players, and current uptime

## Setup
1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Open `config.py` and `loopser.py`, swap out the placeholder values with your own:
   - bot token
   - server ID
   - channel ID
   - role ID
   - your Minecraft server address
3. Run it:
   ```
   python main.py
   ```


## Note
Since it checks the server every 60 seconds, players who join and leave within that window might not show up in the "who was online" list.
