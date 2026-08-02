import discord
from discord import app_commands
from config import tree, get_status, client
from datetime import datetime
import asyncio

@tree.command(name="stats", description="Show current Minecraft server stats")
@app_commands.checks.cooldown(1, 10.0)  # 1 use per 10s per person, stops spam
async def stats(interaction: discord.Interaction):
    # defer cuz get_status can take a bit and discord only gives you 3s otherwise
    await interaction.response.defer()

    loop = asyncio.get_event_loop()
    status = await loop.run_in_executor(None, get_status)

    if not status["online"]:
        await interaction.followup.send("🔴 Server is offline.")
        return

    embed = discord.Embed(title="Server Status", color=discord.Color.green())
    embed.add_field(name="Players", value=f"{status['players']}/{status['max_players']}")
    embed.add_field(name="Version", value=status["version"])
    embed.add_field(name="Ping", value=f"{status['latency']}ms")

    # show who's actually online rn
    if status["player_list"]:
        names = ", ".join(p.name for p in status["player_list"])
        embed.add_field(name="Online Players", value=names, inline=False)
    else:
        embed.add_field(name="Online Players", value="No player data available", inline=False)

    # show how long the server's been up this session
    import loopser
    if loopser.session_start is not None:
        duration = datetime.now() - loopser.session_start
        hours, remainder = divmod(int(duration.total_seconds()), 3600)
        minutes, seconds = divmod(remainder, 60)
        embed.add_field(name="Session Uptime", value=f"{hours}h {minutes}m", inline=False)

    await interaction.followup.send(embed=embed)


@tree.command(name="ping", description="Check the bot's latency")
async def ping(interaction: discord.Interaction):
    latency = round(client.latency * 1000)
    await interaction.response.send_message(f"🏓 Pong! {latency}ms")


# catches errors from any slash command, mainly here for the stats cooldown
@tree.error
async def on_app_command_error(interaction: discord.Interaction, error: app_commands.AppCommandError):
    if isinstance(error, app_commands.CommandOnCooldown):
        await interaction.response.send_message(
            f"slow down, try again in {error.retry_after:.1f}s", ephemeral=True
        )
    else:
        raise error
