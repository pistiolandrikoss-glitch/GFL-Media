
import os
import discord
from discord import app_commands
from discord.ext import commands

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# ==============================
# 📂 GFL MEDIA CHANNELS
# ==============================

STRUCTURE = {
    "📌・START HERE": [
        "👋・welcome",
        "📜・rules",
        "📢・announcements",
        "🗺️・server-info",
        "🎭・roles"
    ],
    "📰・GFL MEDIA": [
        "📰・media-news",
        "📅・fixtures",
        "🏆・match-results",
        "🌟・team-of-the-week",
        "🥇・player-of-the-month",
        "⚽・top-scorers",
        "🎥・highlights",
        "🎙️・interviews"
    ],
    "🎨・MEDIA TEAM": [
        "💬・media-chat",
        "📋・media-planning",
        "✅・media-tasks",
        "📸・gfx-showcase",
        "🚩・banners",
        "👕・kits-design",
        "🖼️・thumbnails",
        "📦・media-uploads"
    ],
    "📣・CONTENT & SOCIALS": [
        "📱・social-media",
        "🎬・video-ideas",
        "✍️・captions",
        "📨・content-submissions"
    ],
    "🌍・COMMUNITY": [
        "💬・general-chat",
        "📷・media-sharing",
        "🤝・partnerships",
        "🎫・support"
    ],
    "🛡️・STAFF": [
        "🛡️・staff-chat",
        "📋・staff-logs",
        "🚨・reports",
        "📁・staff-files"
    ]
}

VOICE_CHANNELS = {
    "🔊・VOICE CHANNELS": [
        "🔊・General Voice",
        "🎙️・Media Team Room",
        "⚽・Match Discussion",
        "🎮・Gaming Room",
        "🔒・Staff Room"
    ]
}

# ==============================
# 🎭 GFL MEDIA ROLES
# ==============================

ROLES = [
    ("👑・Owner", 0xF1C40F),
    ("🛡️・Head Admin", 0xC0392B),
    ("🔨・Admin", 0xE74C3C),
    ("🧰・Moderator", 0xE67E22),
    ("🎨・Media Team", 0x9B59B6),
    ("📸・GFX Designer", 0xE84393),
    ("🎙️・Match Reporter", 0x3498DB),
    ("✍️・Content Creator", 0x2980B9),
    ("👔・Manager", 0x27AE60),
    ("🏟️・Club Owner", 0x16A085),
    ("⚽・Player", 0x2ECC71),
    ("🤝・Partner", 0x1ABC9C),
    ("⭐・VIP", 0xF39C12),
    ("🎮・Member", 0xBDC3C7),
    ("🤖・Bots", 0x7F8C8D)
]

# ==============================
# ⚙️ SETUP FUNCTIONS
# ==============================

async def create_channels(guild):
    created = 0
    skipped = 0

    all_categories = list(STRUCTURE.items()) + list(VOICE_CHANNELS.items())

    for category_name, channels in all_categories:
        category = discord.utils.get(
            guild.categories, name=category_name
        )

        if category is None:
            category = await guild.create_category(category_name)

        for name in channels:
            if name in [c.name for c in guild.channels]:
                skipped += 1
                continue

            if category_name in VOICE_CHANNELS:
                await guild.create_voice_channel(
                    name, category=category
                )
            else:
                await guild.create_text_channel(
                    name, category=category
                )

            created += 1

    return created, skipped


async def create_roles(guild):
    created = 0
    skipped = 0

    for name, color in ROLES:
        if discord.utils.get(guild.roles, name=name):
            skipped += 1
            continue

        await guild.create_role(
            name=name,
            colour=discord.Colour(color),
            mentionable=False,
            reason="GFL Media setup"
        )
        created += 1

    return created, skipped


def allowed(interaction):
    return (
        interaction.guild is not None
        and interaction.user.guild_permissions.manage_guild
    )


# ==============================
# 🤖 BOT EVENTS
# ==============================

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"GFL Media Bot online: {bot.user}")


# ==============================
# 📂 CHANNEL SETUP
# ==============================

@bot.tree.command(
    name="setup_media",
    description="Create GFL Media channels"
)
@app_commands.guild_only()
async def setup_media(interaction: discord.Interaction):

    if not allowed(interaction):
        await interaction.response.send_message(
            "❌ You need Manage Server permission.",
            ephemeral=True
        )
        return

    await interaction.response.defer(ephemeral=True)

    created, skipped = await create_channels(
        interaction.guild
    )

    await interaction.followup.send(
        f"✅ **GFL Media Channels Ready!**\n"
        f"📂 New channels: {created}\n"
        f"⏭️ Already existed: {skipped}",
        ephemeral=True
    )


# ==============================
# 🎭 ROLE SETUP
# ==============================

@bot.tree.command(
    name="setup_roles",
    description="Create GFL Media roles"
)
@app_commands.guild_only()
async def setup_roles(interaction: discord.Interaction):

    if not allowed(interaction):
        await interaction.response.send_message(
            "❌ You need Manage Server permission.",
            ephemeral=True
        )
        return

    await interaction.response.defer(ephemeral=True)

    created, skipped = await create_roles(
        interaction.guild
    )

    await interaction.followup.send(
        f"✅ **GFL Media Roles Ready!**\n"
        f"🎭 New roles: {created}\n"
        f"⏭️ Already existed: {skipped}",
        ephemeral=True
    )


# ==============================
# 🚀 FULL GFL SETUP
# ==============================

@bot.tree.command(
    name="gfl_setup",
    description="Create all GFL Media channels and roles"
)
@app_commands.guild_only()
async def gfl_setup(interaction: discord.Interaction):

    if not allowed(interaction):
        await interaction.response.send_message(
            "❌ You need Manage Server permission.",
            ephemeral=True
        )
        return

    await interaction.response.defer(ephemeral=True)

    channels, skipped_channels = await create_channels(
        interaction.guild
    )

    roles, skipped_roles = await create_roles(
        interaction.guild
    )

    await interaction.followup.send(
        f"🚀 **GFL MEDIA SETUP COMPLETE!**\n\n"
        f"📂 New channels: {channels}\n"
        f"⏭️ Existing channels: {skipped_channels}\n\n"
        f"🎭 New roles: {roles}\n"
        f"⏭️ Existing roles: {skipped_roles}\n\n"
        f"✅ Nothing existing was deleted.",
        ephemeral=True
    )


# ==============================
# ▶️ START BOT
# ==============================

if not TOKEN:
    raise RuntimeError(
        "DISCORD_TOKEN missing from Railway Variables!"
    )

bot.run(TOKEN)
