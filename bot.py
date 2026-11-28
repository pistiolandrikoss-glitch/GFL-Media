import os
import discord
from discord import app_commands
from discord.ext import commands

TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("GUILD_ID")  # Optional: your server ID for instant command updates

# The bot reuses matching categories/channels and never deletes anything.
SERVER_LAYOUT = [
    ("📢・INFORMATION", [
        ("welcome", "text"), ("announcements", "text"), ("server-rules", "text"),
        ("roles", "text"), ("server-updates", "text"), ("faq", "text"),
    ]),
    ("🎨・MEDIA & GFX", [
        ("media-chat", "text"), ("gfx-showcase", "text"), ("gfx-requests", "text"),
        ("banners", "text"), ("logos", "text"), ("kits-and-shirts", "text"),
        ("thumbnails", "text"), ("wallpapers", "text"), ("edits", "text"),
        ("media-feedback", "text"),
    ]),
    ("⚽・MATCH CENTER", [
        ("fixtures", "text"), ("matchday-announcements", "text"), ("live-match-chat", "text"),
        ("match-results", "text"), ("match-reports", "text"), ("match-highlights", "text"),
        ("league-table", "text"), ("cup-draws", "text"),
    ]),
    ("📊・PLAYER STATISTICS", [
        ("top-scorers", "text"), ("top-assists", "text"), ("player-stats", "text"),
        ("clean-sheets", "text"), ("player-ratings", "text"), ("records", "text"),
    ]),
    ("🏆・AWARDS & RANKINGS", [
        ("team-of-the-week", "text"), ("player-of-the-month", "text"),
        ("goal-of-the-month", "text"), ("save-of-the-month", "text"),
        ("golden-boot", "text"), ("season-awards", "text"), ("power-rankings", "text"),
    ]),
    ("🎭・ROLEPLAY CENTER", [
        ("rp-news", "text"), ("rp-chat", "text"), ("club-applications", "text"),
        ("manager-applications", "text"), ("contracts", "text"), ("transfers", "text"),
        ("press-conferences", "text"), ("interviews", "text"), ("rp-scenarios", "text"),
    ]),
    ("💼・TRANSFER MARKET", [
        ("transfer-news", "text"), ("players-for-sale", "text"), ("players-wanted", "text"),
        ("loan-deals", "text"), ("free-agents", "text"), ("transfer-confirmations", "text"),
    ]),
    ("💬・COMMUNITY", [
        ("general-chat", "text"), ("football-talk", "text"), ("predictions", "text"),
        ("polls", "text"), ("memes", "text"), ("suggestions", "text"),
    ]),
    ("🤝・PARTNERSHIPS", [
        ("partnership-info", "text"), ("partner-advertisements", "text"),
        ("collaborations", "text"),
    ]),
    ("🔊・VOICE ROOMS", [
        ("General Voice", "voice"), ("Matchday Voice", "voice"),
        ("Media Team Voice", "voice"), ("Staff Voice", "voice"),
    ]),
    ("🛡️・STAFF AREA", [
        ("staff-chat", "text"), ("staff-announcements", "text"),
        ("media-team", "text"), ("match-admin", "text"),
        ("reports-and-logs", "text"), ("staff-voice", "voice"),
    ]),
]

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def setup_hook():
    try:
        if GUILD_ID:
            guild = discord.Object(id=int(GUILD_ID))
            bot.tree.copy_global_to(guild=guild)
            synced = await bot.tree.sync(guild=guild)
            print(f"Synced {len(synced)} slash command(s) to server {GUILD_ID}.")
        else:
            synced = await bot.tree.sync()
            print(f"Synced {len(synced)} global slash command(s).")
    except Exception as exc:
        print(f"Slash-command sync failed: {exc}")


@bot.event
async def on_ready():
    print(f"Bot online: {bot.user} (ID: {bot.user.id})")


@bot.tree.command(
    name="setup_media",
    description="Create the complete football media server categories and channels."
)
@app_commands.default_permissions(manage_channels=True)
@app_commands.checks.has_permissions(manage_channels=True)
async def setup_media(interaction: discord.Interaction):
    guild = interaction.guild
    if guild is None:
        await interaction.response.send_message(
            "Use this command inside your Discord server.", ephemeral=True
        )
        return

    await interaction.response.defer(ephemeral=True, thinking=True)

    created_categories = 0
    created_channels = 0
    reused_categories = 0
    reused_channels = 0

    try:
        for category_name, channel_list in SERVER_LAYOUT:
            category = discord.utils.get(guild.categories, name=category_name)

            if category is None:
                category = await guild.create_category(
                    category_name,
                    reason="Media server layout setup"
                )
                created_categories += 1
            else:
                reused_categories += 1

            for channel_name, channel_type in channel_list:
                # Reuse an existing channel with the same name and type anywhere in the server.
                existing = discord.utils.get(guild.channels, name=channel_name)
                if existing is not None:
                    if channel_type == "text" and isinstance(existing, discord.TextChannel):
                        reused_channels += 1
                        continue
                    if channel_type == "voice" and isinstance(existing, discord.VoiceChannel):
                        reused_channels += 1
                        continue

                if channel_type == "voice":
                    await guild.create_voice_channel(
                        channel_name, category=category,
                        reason="Media server layout setup"
                    )
                else:
                    await guild.create_text_channel(
                        channel_name, category=category,
                        reason="Media server layout setup"
                    )
                created_channels += 1

        await interaction.followup.send(
            "✅ **Media server setup complete!**\n"
            f"Categories created: **{created_categories}**\n"
            f"Channels created: **{created_channels}**\n"
            f"Existing categories reused: **{reused_categories}**\n"
            f"Existing channels reused: **{reused_channels}**\n\n"
            "Nothing was deleted. You can run `/setup_media` again safely.",
            ephemeral=True
        )
    except discord.Forbidden:
        await interaction.followup.send(
            "❌ I don't have permission to manage channels. Give me **Manage Channels** "
            "and move my role above any roles that restrict channel management.",
            ephemeral=True
        )
    except discord.HTTPException as exc:
        await interaction.followup.send(
            f"Discord returned an error while creating the layout: `{exc}`",
            ephemeral=True
        )


@setup_media.error
async def setup_media_error(interaction: discord.Interaction, error: app_commands.AppCommandError):
    if isinstance(error, app_commands.MissingPermissions):
        message = "You need the **Manage Channels** permission to use this command."
    else:
        message = f"An error occurred: `{error}`"

    if interaction.response.is_done():
        await interaction.followup.send(message, ephemeral=True)
    else:
        await interaction.response.send_message(message, ephemeral=True)


if not TOKEN:
    raise RuntimeError("Missing DISCORD_TOKEN environment variable. Add your bot token to the hosting service variables.")

bot.run(TOKEN)
