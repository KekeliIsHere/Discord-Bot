import discord
import asyncio
import re   # regular expressions for parsing

class MyClient(discord.Client):
    async def on_ready(self):
        print(f"✅ Logged in as {self.user}")

    async def on_message(self, message):
        if message.author == self.user:
            return

        # Test hello command
        if message.content.startswith("$hello"):
            await message.channel.send("Hello there! How can I assist you today?")

        # Reminder command
        if message.content.startswith("$remindme"):
            parts = message.content.split(maxsplit=2)
            if len(parts) < 3:
                await message.channel.send("Usage: $remindme 10s Take a break")
                return

            time_str = parts[1]   # e.g. "1h30m20s"
            reminder = parts[2]   # e.g. "Take a break"

            # Convert "1h30m20s" into total seconds
            seconds = self.parse_time(time_str)
            if seconds is None or seconds <= 0:
                await message.channel.send("Invalid time format. Please use terms like `10s`, `5m`, `2h`, `1d`, or combos like `1h30m`.")
                return

            await message.channel.send(f"For sure. I'll remind you in **{time_str}**.")
            await asyncio.sleep(seconds)
            await message.channel.send(f"It's time⌚: {reminder}")

    # Helper function to parse time
    def parse_time(self, time_str: str) -> int | None:
        """
        Takes a string like '1h30m20s' and converts to seconds.
        Supports d (days), h (hours), m (minutes), s (seconds).
        """
        time_str = time_str.lower()
        matches = re.findall(r"(\d+)([dhms])", time_str)

        if not matches:
            return None

        seconds = 0
        for amount, unit in matches:
            amount = int(amount)
            if unit == "d":
                seconds += amount * 86400   # 1 day = 86400s
            elif unit == "h":
                seconds += amount * 3600
            elif unit == "m":
                seconds += amount * 60
            elif unit == "s":
                seconds += amount
        return seconds


# Create client with intents
intents = discord.Intents.default()
intents.message_content = True
client = MyClient(intents=intents)

client.run('TOKEN')

