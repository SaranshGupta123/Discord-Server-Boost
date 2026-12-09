import discord
import os
from discord import app_commands

class BitBoost(discord.Client):
    def __init__(self):
        super().__init__(
            intents=discord.Intents.default()
        )
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

bot = BitBoost()

@bot.event
async def on_ready():
    print(f"BitBoost online: {bot.user}")

@bot.tree.command(
    name="boosts",
    description="Check server boost status"
)
@app_commands.guild_only()
async def boosts(interaction: discord.Interaction):
    guild = interaction.guild

    embed = discord.Embed(
        title="BitBoost | Server Statistics",
        color=0x5865F2
    )

    embed.add_field(
        name="Server",
        value=guild.name
    )
    embed.add_field(
        name="Total Boosts",
        value=str(guild.premium_subscription_count or 0)
    )
    embed.add_field(
        name="Boost Level",
        value=str(guild.premium_tier)
    )

    await interaction.response.send_message(embed=embed)

@bot.tree.command(
    name="invite",
    description="Create a server invite"
)
@app_commands.guild_only()
@app_commands.checks.has_permissions(create_instant_invite=True)
async def invite(interaction: discord.Interaction):
    link = await interaction.channel.create_invite(
        max_age=3600,
        max_uses=1
    )
    await interaction.response.send_message(
        f"Server invite: {link.url}",
        ephemeral=True
    )

bot.run(os.environ["DISCORD_BOT_TOKEN"])