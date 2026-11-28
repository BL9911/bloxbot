import os
import discord
from discord import app_commands
from dotenv import load_dotenv
from roblox_api import format_game_info, get_game_info, place_id_to_universe_id

#take token from .env file
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

#initializes connection with default intents (permissions)
intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

#discord embed (feature)
def build_game_embed(info: dict) -> discord.Embed:
    badge = " ✅" if info["verified"] else ""
    embed = discord.Embed(
        title=info["name"],
        url=info["url"],
        description=info["description"],
        color=discord.Color.blurple(), #standard Discord color
    )

    #fields for data
    embed.add_field(
        name="Creator",
        value=f"{info['creator']}{badge} ({info['creator_type']})",
        inline=True,
    )
    embed.add_field(name="Playing", value=f"{info['playing']:,}", inline=True)
    embed.add_field(name="Visits", value=f"{info['visits']:,}", inline=True)

    embed.add_field(name="Favorites", value=f"{info['favorites']:,}", inline=True)
    embed.add_field(name="Genre", value=info["genre"], inline=True)
    embed.add_field(name="Updated", value=info["updated"], inline=True)

    embed.set_footer(
        text=f"Max Players: {info['max_players']} - Place ID: {info['place_id']} - Universe ID: {info['universe_id']}"
    )
    return embed

#event that runs when bot is ready
@client.event
async def on_ready():
    await tree.sync()  #syncs command tree with Discord
    print(f'Logged in as {client.user}')

@tree.command(name="gameinfo", description="Get Roblox game info by place ID")
@app_commands.describe(game_id="The Roblox place ID")
async def get_game_info_command(interaction: discord.Interaction, game_id: str):
    await interaction.response.defer()  #acknowledge the command to avoid timeout

    #convert place ID to universe ID
    universe_id = place_id_to_universe_id(game_id)
    if not universe_id:
        await interaction.followup.send("Place ID not found or an error occurred.")
        return

    #fetch and format game info
    raw_info = get_game_info(universe_id)
    game_info = format_game_info(raw_info)
    if not game_info:
        await interaction.followup.send("Game not found from Universe ID.")
        return

    #build and send the embed
    embed = build_game_embed(game_info)
    await interaction.followup.send(embed=embed)

#error if .env is missing or token variable is empty
if __name__ == "__main__":
    if not TOKEN:
        raise ValueError("DISCORD_TOKEN not found")
    client.run(TOKEN)