import discord
from config import tree, get_status
from datetime import datetime

@tree.command(name="stats", description="Show current Minecraft server stats")
async def stats(interaction: discord.Interaction):
    status = get_status()
    if not status["online"]:
        await interaction.response.send_message("🔴 Server is offline.")
        return

    embed = discord.Embed(title="Server Status", color=discord.Color.green())
    embed.add_field(name="Players", value=f"{status['players']}/{status['max_players']}")
    embed.add_field(name="Version", value=status["version"])
    embed.add_field(name="Ping", value=f"{status['latency']}ms")

    # ts show who's actually online rn
    if status["player_list"]:
        names = ", ".join(p.name for p in status["player_list"])
        embed.add_field(name="Online Players", value=names, inline=False)
    else:
        embed.add_field(name="Online Players", value="No player data available", inline=False)

    # ts show how long the server's been up this session
    import loopser
    if loopser.session_start is not None:
        duration = datetime.now() - loopser.session_start
        hours, remainder = divmod(int(duration.total_seconds()), 3600)
        minutes, seconds = divmod(remainder, 60)
        embed.add_field(name="Session Uptime", value=f"{hours}h {minutes}m", inline=False)

    await interaction.response.send_message(embed=embed)
