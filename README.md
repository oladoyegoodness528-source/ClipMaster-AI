# ClipMaster-AI
 AI-powered Telegram video clipping bot

import os
import logging
import tempfile
import subprocess
from pathlib import Path

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = os.environ["BOT_TOKEN"]
MAX_SIZE = 1900 * 1024 * 1024

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to ClipMaster AI! 🎬\n\n"
        "Send me a video and I'll split it into short clips.\n"
        "Use /clip 30 to make 30-second clips."
    )


async def clip_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message
    seconds = 30

    if context.args:
        try:
            seconds = int(context.args[0])
            if not 10 <= seconds <= 60:
                raise ValueError()
        except ValueError:
            await message.reply_text("Choose a clip length between 10 and 60 seconds.")
            return

    video = message.video
    if not video:
        await message.reply_text("Please send a video using Telegram.")
        return

    if video.file_size and video.file_size > MAX_SIZE:
        await message.reply_text("This video is too large for this bot.")
        return

    status = await message.reply_text("🎬 Processing your video...")

    with tempfile.TemporaryDirectory() as temp:
        source = Path(temp) / "input.mp4"
        telegram_file = await context.bot.get_file(video.file_id)
        await telegram_file.download_to_drive(source)

        result = subprocess.run(
            [
                "ffmpeg", "-y", "-i", str(source),
                "-map", "0:v:0", "-map", "0:a?",
                "-c:v", "libx264", "-preset", "ultrafast",
                "-c:a", "aac", "-f", "segment",
                "-segment_time", str(seconds),
                "-reset_timestamps", "1",
                str(Path(temp) / "clip_%03d.mp4"),
            ],
            capture_output=True,
            text=True,
        )

        if result.returncode != 0:
            await status.edit_text("Sorry, video processing failed.")
            log.error(result.stderr[-2000:])
            return

        clips = sorted(Path(temp).glob("clip_*.mp4"))

        if not clips:
            await status.edit_text("No clips were created.")
            return

        await status.edit_text(f"✅ Created {len(clips)} clips!")

        for number, clip in enumerate(clips, 1):
            with clip.open("rb") as file:
                await message.reply_video(
                    video=file,
                    caption=f"🎬 Clip {number}/{len(clips)} | ClipMaster AI"
                )


async def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("clip", clip_video))
    app.add_handler(MessageHandler(filters.VIDEO, clip_video))

    print("ClipMaster AI is running!")
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await asyncio.Event().wait()


if __name__ == "__main__":
    import asyncio
    import nest_asyncio
    nest_asyncio.apply()
    import asyncio
    asyncio.run(main())
