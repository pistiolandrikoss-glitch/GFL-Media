# Football Media Discord Bot

A separate Discord bot that creates a complete football/media server layout.

## What it creates

- Information and announcements
- Media & GFX (banners, logos, kits, thumbnails, edits)
- Match center (fixtures, results, reports, highlights)
- Player statistics (scorers, assists, clean sheets)
- Awards and rankings (Team of the Week, Player of the Month, Golden Boot)
- Roleplay center (clubs, managers, contracts, press conferences)
- Transfer market
- Community and partnerships
- Voice rooms
- Staff area

## Setup

1. Upload `bot.py`, `requirements.txt`, `README.md`, and `.gitignore` to a new GitHub repository.
2. In your hosting service (for example Railway), connect that repository.
3. Add the environment variable `DISCORD_TOKEN` with your bot token.
4. Optional: add `GUILD_ID` with your Discord server ID. This makes the slash command appear faster for that server.
5. Set the start command to `python bot.py` if your host asks for one.
6. In the Discord Developer Portal, enable the **bot** installation option and invite the bot to your server with the **Manage Channels** permission. The bot also needs **View Channels**.
7. In your server, run `/setup_media`.

## Important

- Run `/setup_media` as a member with **Manage Channels** permission.
- The bot itself needs **Manage Channels** permission.
- It reuses matching categories and channels where possible.
- It does not delete or rename existing channels.
- Do not upload your real token, `.env` file, or secrets to GitHub. Put the token only in your host's Variables/Environment settings.
