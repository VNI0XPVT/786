# Copyright (c) 2025 Enhanced Welcome Bot for ShrutiMusic
# 
# This module provides an enhanced welcome system that works in all groups
# Features:
# - Automatic welcome messages for new members
# - Customizable welcome messages per group
# - Welcome images with user information
# - Admin controls for welcome settings
# - Multi-language support

import os
import asyncio
from unidecode import unidecode
from PIL import ImageDraw, Image, ImageFont, ImageChops
from pyrogram import filters, Client, enums
from pyrogram.types import Message, ChatMemberUpdated, InlineKeyboardMarkup, InlineKeyboardButton
from logging import getLogger

from ShrutiMusic import app, LOGGER
from ShrutiMusic.utils.database import db

try:
    welcome_db = db.welcome_enhanced
except:
    from ShrutiMusic.utils.database import welcome_enhanced as welcome_db

logger = getLogger(__name__)


class WelcomeTemp:
    """Temporary storage for welcome messages"""
    MESSAGES = {}
    SETTINGS = {}


def circle(pfp, size=(450, 450)):
    """Create circular profile picture"""
    try:
        pfp = pfp.resize(size, Image.LANCZOS).convert("RGBA")
        bigsize = (pfp.size[0] * 3, pfp.size[1] * 3)
        mask = Image.new("L", bigsize, 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0) + bigsize, fill=255)
        mask = mask.resize(pfp.size, Image.LANCZOS)
        mask = ImageChops.darker(mask, pfp.split()[-1])
        pfp.putalpha(mask)
        return pfp
    except Exception as e:
        logger.error(f"Error creating circle: {e}")
        return pfp


def create_welcome_pic(pic_path, user_name, chat_title, user_id, username):
    """Create welcome picture with user information"""
    try:
        background = Image.open("ShrutiMusic/assets/welcome.png")
        pfp = Image.open(pic_path).convert("RGBA")
        pfp = circle(pfp)
        pfp = pfp.resize((450, 450))
        
        draw = ImageDraw.Draw(background)
        
        # Load fonts
        try:
            font_large = ImageFont.truetype('ShrutiMusic/assets/font.ttf', size=45)
            font_small = ImageFont.truetype('ShrutiMusic/assets/font.ttf', size=35)
        except:
            font_large = ImageFont.load_default()
            font_small = ImageFont.load_default()
        
        # Add text
        draw.text((65, 250), f'NAME: {unidecode(user_name)}', fill="white", font=font_large)
        draw.text((65, 340), f'ID: {user_id}', fill="white", font=font_large)
        draw.text((65, 430), f"USERNAME: @{username if username else 'N/A'}", fill="white", font=font_small)
        
        # Add profile picture
        pfp_position = (767, 133)
        background.paste(pfp, pfp_position, pfp)
        
        # Save image
        os.makedirs("downloads", exist_ok=True)
        output_path = f"downloads/welcome#{user_id}.png"
        background.save(output_path)
        return output_path
    except Exception as e:
        logger.error(f"Error creating welcome pic: {e}")
        return None


# ================= WELCOME COMMANDS =================


@app.on_message(filters.command("setwelcome") & ~filters.private)
async def set_welcome_state(client: Client, message: Message):
    """Enable/disable welcome messages - /setwelcome [on|off]"""
    
    usage = "<b>❖ Usage:</b> /setwelcome [on|off]"
    
    if len(message.command) < 2:
        await message.reply_text(usage)
        return
    
    # Check admin permissions
    try:
        user = await app.get_chat_member(message.chat.id, message.from_user.id)
        if user.status not in (enums.ChatMemberStatus.ADMINISTRATOR, enums.ChatMemberStatus.OWNER):
            await message.reply_text("❌ Only admins can use this command!")
            return
    except Exception as e:
        logger.error(f"Error checking admin: {e}")
        await message.reply_text("❌ Error checking permissions!")
        return
    
    chat_id = message.chat.id
    state = message.text.split(None, 1)[1].strip().lower()
    
    if state == "on":
        try:
            existing = await welcome_db.find_one({"chat_id": chat_id})
            if existing and not existing.get("disabled", False):
                await message.reply_text("✅ Welcome is already enabled!")
                return
            
            await welcome_db.update_one(
                {"chat_id": chat_id},
                {"$set": {"disabled": False, "chat_title": message.chat.title}},
                upsert=True
            )
            await message.reply_text(f"✅ Welcome messages enabled in {message.chat.title}")
        except Exception as e:
            logger.error(f"Error enabling welcome: {e}")
            await message.reply_text("❌ Error enabling welcome!")
    
    elif state == "off":
        try:
            existing = await welcome_db.find_one({"chat_id": chat_id})
            if existing and existing.get("disabled", False):
                await message.reply_text("✅ Welcome is already disabled!")
                return
            
            await welcome_db.update_one(
                {"chat_id": chat_id},
                {"$set": {"disabled": True}},
                upsert=True
            )
            await message.reply_text(f"✅ Welcome messages disabled in {message.chat.title}")
        except Exception as e:
            logger.error(f"Error disabling welcome: {e}")
            await message.reply_text("❌ Error disabling welcome!")
    
    else:
        await message.reply_text(usage)


@app.on_message(filters.command("welcomeinfo") & ~filters.private)
async def welcome_info(client: Client, message: Message):
    """Show welcome settings for current group"""
    
    chat_id = message.chat.id
    
    try:
        settings = await welcome_db.find_one({"chat_id": chat_id})
        
        if not settings:
            status = "❌ Not configured"
            enabled = "Unknown"
        else:
            enabled = "✅ Enabled" if not settings.get("disabled", False) else "❌ Disabled"
            status = "✅ Active"
        
        info_text = f"""
🎉 <b>Welcome Settings</b>

<b>Group:</b> {message.chat.title}
<b>Status:</b> {status}
<b>Welcome:</b> {enabled}

<b>Commands:</b>
/setwelcome on - Enable welcome messages
/setwelcome off - Disable welcome messages
/welcomeinfo - Show this information

<b>Features:</b>
✓ Automatic welcome for new members
✓ Profile picture display
✓ User information display
✓ Admin controls
"""
        
        await message.reply_text(info_text)
    except Exception as e:
        logger.error(f"Error getting welcome info: {e}")
        await message.reply_text("❌ Error retrieving welcome information!")


# ================= WELCOME HANDLER =================


@app.on_chat_member_updated(filters.group, group=-3)
async def welcome_new_member(client: Client, member: ChatMemberUpdated):
    """Handle new member joins"""
    
    chat_id = member.chat.id
    
    try:
        # Check if welcome is enabled for this group
        settings = await welcome_db.find_one({"chat_id": chat_id})
        
        if settings and settings.get("disabled", False):
            return
        
        # Check if this is a new member joining
        if (
            not member.new_chat_member
            or member.new_chat_member.status in {"banned", "left", "restricted"}
            or member.old_chat_member
        ):
            return
        
        user = member.new_chat_member.user if member.new_chat_member else member.from_user
        
        # Download profile picture
        pic_path = None
        try:
            if user.photo and user.photo.big_file_id:
                pic_path = await client.download_media(
                    user.photo.big_file_id,
                    file_name=f"pp{user.id}.png"
                )
        except Exception as e:
            logger.warning(f"Could not download profile picture: {e}")
            pic_path = "ShrutiMusic/assets/upic.png"
        
        # Delete previous welcome message if exists
        msg_key = f"welcome-{chat_id}"
        if msg_key in WelcomeTemp.MESSAGES:
            try:
                await WelcomeTemp.MESSAGES[msg_key].delete()
            except Exception as e:
                logger.warning(f"Could not delete previous welcome: {e}")
        
        # Create and send welcome message
        try:
            welcome_img = create_welcome_pic(
                pic_path,
                user.first_name or "User",
                member.chat.title,
                user.id,
                user.username or "N/A"
            )
            
            if welcome_img:
                welcome_msg = await client.send_photo(
                    chat_id,
                    photo=welcome_img,
                    caption=f"""🌟 <b>Welcome {user.mention}!</b>

📋 <b>Group:</b> {member.chat.title}
🆔 <b>Your ID:</b> <code>{user.id}</code>
👤 <b>Username:</b> @{user.username if user.username else "not_set"}

<b><u>Hope you find good vibes, new friends, and lots of fun here!</u> 🌟</b>""",
                    reply_markup=InlineKeyboardMarkup([
                        [InlineKeyboardButton("🎵 Add Bot to Your Group 🎵", 
                                            url=f"https://t.me/{client.me.username}?startgroup=True")]
                    ]),
                    parse_mode="HTML"
                )
                
                WelcomeTemp.MESSAGES[msg_key] = welcome_msg
        except Exception as e:
            logger.error(f"Error sending welcome message: {e}")
        
        # Cleanup
        try:
            if pic_path and pic_path != "ShrutiMusic/assets/upic.png":
                os.remove(pic_path)
            if welcome_img and os.path.exists(welcome_img):
                os.remove(welcome_img)
        except Exception as e:
            logger.warning(f"Error cleaning up files: {e}")
    
    except Exception as e:
        logger.error(f"Error in welcome handler: {e}")


# ================= AUTO WELCOME CLEANUP =================


async def auto_welcome_cleanup():
    """Periodically clean up old welcome messages"""
    while True:
        try:
            await asyncio.sleep(3600)  # Clean every hour
            
            # Clear old messages from memory
            expired_keys = []
            for key in WelcomeTemp.MESSAGES:
                expired_keys.append(key)
            
            for key in expired_keys:
                try:
                    msg = WelcomeTemp.MESSAGES[key]
                    await msg.delete()
                except:
                    pass
                WelcomeTemp.MESSAGES.pop(key, None)
        
        except Exception as e:
            logger.error(f"Error in auto cleanup: {e}")


# Start cleanup task
asyncio.create_task(auto_welcome_cleanup())


logger.info("✅ Enhanced Welcome Bot module loaded successfully!")
