import discord
from discord import app_commands
from discord.ext import tasks
from mcstatus import JavaServer

TOKEN = "YOUR_BOT_TOKEN_HERE"
GUILD_ID = "YOUR_SERVER_ID_HERE"

intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)
server = JavaServer.lookup("YOUR_SERVER_ADDRESS_HERE")

# gets the current status of the mc server
def get_status():
    try:
        status = server.status()
        return {
            "online": True,
            "players": status.players.online,
            "max_players": status.players.max,
            "version": status.version.name,
            "latency": round(status.latency, 1),
            "player_list": status.players.sample,
        }
    except Exception:
        # server probably offline or unreachable
        return {"online": False}
