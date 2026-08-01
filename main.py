from config import client, tree, TOKEN
from loopser import check_server
import odstats # this needs to be imported so the /stats command actually registers

@client.event
async def on_ready():
    await tree.sync()
    print(f"Logged in as {client.user}")
    check_server.start()

client.run(TOKEN)
