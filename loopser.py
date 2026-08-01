from discord.ext import tasks
from config import client, get_status
from datetime import datetime

was_online = False
session_start = None
session_players = set() # keeps track of everyone who joined this session(surveillance state)

@tasks.loop(seconds=60)
async def check_server():
    global was_online, session_start, session_players
    status = get_status()
    channel = client.get_channel("YOUR_CHANNEL_ID_HERE")
    role_mention = "<@&YOUR_ROLE_ID_HERE>"

    if status["online"]:
        # add whoever is online right now to the session set(doest work if the player joined and left withing 60s btw)
        if status["player_list"]:
            for p in status["player_list"]:
                session_players.add(p.name)

        if not was_online:
            # when server just turned on
            session_start = datetime.now()
            session_players = set()
            await channel.send(f"{role_mention} The server is online! 🟢 ({status['players']}/{status['max_players']} players)")

    elif not status["online"] and was_online:
        # used when server just went down, figure out how long it was up for
        if session_start is not None:
            duration = datetime.now() - session_start
            hours, remainder = divmod(int(duration.total_seconds()), 3600)
            minutes, seconds = divmod(remainder, 60)

            if session_players:
                names = ", ".join(sorted(session_players))
                await channel.send(f"{role_mention} The server just went offline. 🔴 Session lasted {hours}h {minutes}m.\nPlayers online during this session: {names}")
            else:
                await channel.send(f"{role_mention} The server just went offline. 🔴 Session lasted {hours}h {minutes}m.")
        else:
            # bot must have restarted mid session, no start time to compare
            await channel.send(f"{role_mention} The server just went offline. 🔴")

    was_online = status["online"]
