# Copyright (c) 2025 OSINT Module for ShrutiMusic
# OSINT Commands - Restricted to Private Group Only
# 
# This module provides OSINT (Open Source Intelligence) commands
# that are restricted to a private group for security purposes.
#
# Features:
# - Phone number lookup
# - SMS lookup
# - Aadhar information
# - Family information
# - Vehicle information
#
# All commands work ONLY in the designated private group

import asyncio
import json
import requests
from pyrogram import filters, Client
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from pyrogram.errors import FloodWait
from logging import getLogger

from ShrutiMusic import app, LOGGER
from ShrutiMusic.misc import SUDOERS
from config import OWNER_ID

logger = getLogger(__name__)

# ================= CONFIG =================

# Private group ID where OSINT commands work
PRIVATE_GROUP_ID = -1002401784535  # Replace with your private group ID
PRIVATE_GROUP_LINK = "https://t.me/OsintInformationGroup"

# API Configuration
API_BASE_URL = "http://api.subhxcosmo.in/api"
API_KEY_VNIOX = "VNIOX"
API_KEY_VINOX2 = "VINOX2"

# =========================================


def make_api_request(api_type, term, api_key):
    """Make API request to OSINT service"""
    try:
        response = requests.get(
            API_BASE_URL,
            params={"key": api_key, "type": api_type, "term": term},
            timeout=10
        )
        response.raise_for_status()
        data = response.json()
        
        # Remove unnecessary fields
        for key in ["owner", "cached", "proxyUsed", "attempt"]:
            data.pop(key, None)
        
        return data.get("result", data)
    except requests.exceptions.Timeout:
        return {"error": "Request timeout. Please try again."}
    except requests.exceptions.ConnectionError:
        return {"error": "Connection error. API service unavailable."}
    except Exception as e:
        return {"error": str(e)}


def is_private_group(chat_id):
    """Check if the message is from the private group"""
    return chat_id == PRIVATE_GROUP_ID


def format_result(result):
    """Format API result for display"""
    if isinstance(result, dict):
        if "error" in result:
            return f"❌ <b>Error:</b> {result['error']}"
        
        pretty = json.dumps(result, indent=2, ensure_ascii=False)
        if len(pretty) > 3900:
            pretty = pretty[:3900] + "\n\n... (Result truncated due to length)"
        return f"<pre>{pretty}</pre>"
    return str(result)


def footer_buttons():
    """Create footer buttons"""
    kb = InlineKeyboardMarkup(row_width=2)
    kb.add(
        InlineKeyboardButton("🛒 BUY API", url="https://t.me/SUBHXCOSMO"),
        InlineKeyboardButton("👨‍💻 MADE BY", url="https://t.me/LingTech_Dev")
    )
    return kb


# ================= OSINT COMMANDS =================


@app.on_message(filters.command("num") & ~filters.private)
async def phone_lookup(client: Client, message: Message):
    """Phone number lookup command - /num <phone_number>"""
    
    # Check if command is in private group
    if not is_private_group(message.chat.id):
        await message.reply_text(
            f"🔒 <b>This command is restricted to the private group only!</b>\n\n"
            f"Join here: {PRIVATE_GROUP_LINK}",
            reply_markup=footer_buttons()
        )
        return
    
    # Check if user has permission
    if message.from_user.id != OWNER_ID and message.from_user.id not in SUDOERS:
        await message.reply_text("❌ You don't have permission to use this command.")
        return
    
    # Parse command
    parts = message.text.split()
    if len(parts) < 2:
        await message.reply_text(
            "📱 <b>Phone Number Lookup</b>\n\n"
            "<b>Usage:</b> /num &lt;10_digit_phone_number&gt;\n\n"
            "<b>Example:</b> /num 9876543210",
            reply_markup=footer_buttons()
        )
        return
    
    phone_number = parts[1]
    
    # Validate phone number
    if not phone_number.isdigit() or len(phone_number) != 10:
        await message.reply_text(
            "❌ <b>Invalid phone number!</b>\n\n"
            "Please provide a valid 10-digit Indian phone number.",
            reply_markup=footer_buttons()
        )
        return
    
    # Send searching message
    status_msg = await message.reply_text("🔍 <b>Searching phone information...</b>", parse_mode="HTML")
    
    try:
        # Make API request
        result = make_api_request("mobile", phone_number, API_KEY_VNIOX)
        
        # Format and send result
        formatted_result = format_result(result)
        await status_msg.edit_text(
            f"📱 <b>Phone Lookup Result</b>\n\n{formatted_result}",
            parse_mode="HTML",
            reply_markup=footer_buttons()
        )
    except Exception as e:
        await status_msg.edit_text(
            f"❌ <b>Error:</b> {str(e)}",
            parse_mode="HTML",
            reply_markup=footer_buttons()
        )


@app.on_message(filters.command("tgid") & ~filters.private)
async def sms_lookup(client: Client, message: Message):
    """SMS/Telegram ID lookup - /tgid <telegram_id>"""
    
    # Check if command is in private group
    if not is_private_group(message.chat.id):
        await message.reply_text(
            f"🔒 <b>This command is restricted to the private group only!</b>\n\n"
            f"Join here: {PRIVATE_GROUP_LINK}",
            reply_markup=footer_buttons()
        )
        return
    
    # Check if user has permission
    if message.from_user.id != OWNER_ID and message.from_user.id not in SUDOERS:
        await message.reply_text("❌ You don't have permission to use this command.")
        return
    
    # Parse command
    parts = message.text.split()
    if len(parts) < 2:
        await message.reply_text(
            "📲 <b>SMS/Telegram ID Lookup</b>\n\n"
            "<b>Usage:</b> /tgid &lt;telegram_numeric_id&gt;\n\n"
            "<b>Example:</b> /tgid 1234567890",
            reply_markup=footer_buttons()
        )
        return
    
    tg_id = parts[1]
    
    # Send searching message
    status_msg = await message.reply_text("🔍 <b>Searching SMS information...</b>", parse_mode="HTML")
    
    try:
        # Make API request
        result = make_api_request("sms", tg_id, API_KEY_VNIOX)
        
        # Format and send result
        formatted_result = format_result(result)
        await status_msg.edit_text(
            f"📲 <b>SMS Lookup Result</b>\n\n{formatted_result}",
            parse_mode="HTML",
            reply_markup=footer_buttons()
        )
    except Exception as e:
        await status_msg.edit_text(
            f"❌ <b>Error:</b> {str(e)}",
            parse_mode="HTML",
            reply_markup=footer_buttons()
        )


@app.on_message(filters.command("aadhar") & ~filters.private)
async def aadhar_lookup(client: Client, message: Message):
    """Aadhar number lookup - /aadhar <aadhar_number>"""
    
    # Check if command is in private group
    if not is_private_group(message.chat.id):
        await message.reply_text(
            f"🔒 <b>This command is restricted to the private group only!</b>\n\n"
            f"Join here: {PRIVATE_GROUP_LINK}",
            reply_markup=footer_buttons()
        )
        return
    
    # Check if user has permission
    if message.from_user.id != OWNER_ID and message.from_user.id not in SUDOERS:
        await message.reply_text("❌ You don't have permission to use this command.")
        return
    
    # Parse command
    parts = message.text.split()
    if len(parts) < 2:
        await message.reply_text(
            "🆔 <b>Aadhar Number Lookup</b>\n\n"
            "<b>Usage:</b> /aadhar &lt;12_digit_aadhar_number&gt;\n\n"
            "<b>Example:</b> /aadhar 123456789012",
            reply_markup=footer_buttons()
        )
        return
    
    aadhar_number = parts[1]
    
    # Validate aadhar number
    if not aadhar_number.isdigit() or len(aadhar_number) != 12:
        await message.reply_text(
            "❌ <b>Invalid Aadhar number!</b>\n\n"
            "Please provide a valid 12-digit Aadhar number.",
            reply_markup=footer_buttons()
        )
        return
    
    # Send searching message
    status_msg = await message.reply_text("🔍 <b>Searching Aadhar information...</b>", parse_mode="HTML")
    
    try:
        # Make API request
        result = make_api_request("id_number", aadhar_number, API_KEY_VINOX2)
        
        # Format and send result
        formatted_result = format_result(result)
        await status_msg.edit_text(
            f"🆔 <b>Aadhar Lookup Result</b>\n\n{formatted_result}",
            parse_mode="HTML",
            reply_markup=footer_buttons()
        )
    except Exception as e:
        await status_msg.edit_text(
            f"❌ <b>Error:</b> {str(e)}",
            parse_mode="HTML",
            reply_markup=footer_buttons()
        )


@app.on_message(filters.command("family") & ~filters.private)
async def family_lookup(client: Client, message: Message):
    """Family information lookup - /family <aadhar_number>"""
    
    # Check if command is in private group
    if not is_private_group(message.chat.id):
        await message.reply_text(
            f"🔒 <b>This command is restricted to the private group only!</b>\n\n"
            f"Join here: {PRIVATE_GROUP_LINK}",
            reply_markup=footer_buttons()
        )
        return
    
    # Check if user has permission
    if message.from_user.id != OWNER_ID and message.from_user.id not in SUDOERS:
        await message.reply_text("❌ You don't have permission to use this command.")
        return
    
    # Parse command
    parts = message.text.split()
    if len(parts) < 2:
        await message.reply_text(
            "👨‍👩‍👧‍👦 <b>Family Information Lookup</b>\n\n"
            "<b>Usage:</b> /family &lt;12_digit_aadhar_number&gt;\n\n"
            "<b>Example:</b> /family 123456789012",
            reply_markup=footer_buttons()
        )
        return
    
    aadhar_number = parts[1]
    
    # Validate aadhar number
    if not aadhar_number.isdigit() or len(aadhar_number) != 12:
        await message.reply_text(
            "❌ <b>Invalid Aadhar number!</b>\n\n"
            "Please provide a valid 12-digit Aadhar number.",
            reply_markup=footer_buttons()
        )
        return
    
    # Send searching message
    status_msg = await message.reply_text("🔍 <b>Searching family information...</b>", parse_mode="HTML")
    
    try:
        # Make API request
        result = make_api_request("id_family", aadhar_number, API_KEY_VNIOX)
        
        # Format and send result
        formatted_result = format_result(result)
        await status_msg.edit_text(
            f"👨‍👩‍👧‍👦 <b>Family Information Result</b>\n\n{formatted_result}",
            parse_mode="HTML",
            reply_markup=footer_buttons()
        )
    except Exception as e:
        await status_msg.edit_text(
            f"❌ <b>Error:</b> {str(e)}",
            parse_mode="HTML",
            reply_markup=footer_buttons()
        )


@app.on_message(filters.command("vehiclenum") & ~filters.private)
async def vehicle_lookup(client: Client, message: Message):
    """Vehicle number lookup - /vehiclenum <vehicle_number>"""
    
    # Check if command is in private group
    if not is_private_group(message.chat.id):
        await message.reply_text(
            f"🔒 <b>This command is restricted to the private group only!</b>\n\n"
            f"Join here: {PRIVATE_GROUP_LINK}",
            reply_markup=footer_buttons()
        )
        return
    
    # Check if user has permission
    if message.from_user.id != OWNER_ID and message.from_user.id not in SUDOERS:
        await message.reply_text("❌ You don't have permission to use this command.")
        return
    
    # Parse command
    parts = message.text.split()
    if len(parts) < 2:
        await message.reply_text(
            "🚗 <b>Vehicle Number Lookup</b>\n\n"
            "<b>Usage:</b> /vehiclenum &lt;vehicle_number&gt;\n\n"
            "<b>Example:</b> /vehiclenum DL01AB1234",
            reply_markup=footer_buttons()
        )
        return
    
    vehicle_number = parts[1].upper()
    
    # Send searching message
    status_msg = await message.reply_text("🔍 <b>Searching vehicle information...</b>", parse_mode="HTML")
    
    try:
        # Make API request
        result = make_api_request("vehicle_num", vehicle_number, API_KEY_VNIOX)
        
        # Format and send result
        formatted_result = format_result(result)
        await status_msg.edit_text(
            f"🚗 <b>Vehicle Information Result</b>\n\n{formatted_result}",
            parse_mode="HTML",
            reply_markup=footer_buttons()
        )
    except Exception as e:
        await status_msg.edit_text(
            f"❌ <b>Error:</b> {str(e)}",
            parse_mode="HTML",
            reply_markup=footer_buttons()
        )


@app.on_message(filters.command("osinthelp") & ~filters.private)
async def osint_help(client: Client, message: Message):
    """Show OSINT commands help"""
    
    help_text = """
🕵️ <b>OSINT Commands Help</b>

<b>Available Commands (Private Group Only):</b>

📱 <b>/num &lt;phone_number&gt;</b>
   Get mobile information from phone number
   Example: /num 9876543210

📲 <b>/tgid &lt;telegram_id&gt;</b>
   Get SMS/Mobile information from Telegram ID
   Example: /tgid 1234567890

🆔 <b>/aadhar &lt;aadhar_number&gt;</b>
   Get Aadhar information
   Example: /aadhar 123456789012

👨‍👩‍👧‍👦 <b>/family &lt;aadhar_number&gt;</b>
   Get family information from Aadhar
   Example: /family 123456789012

🚗 <b>/vehiclenum &lt;vehicle_number&gt;</b>
   Get vehicle information
   Example: /vehiclenum DL01AB1234

⚠️ <b>Important:</b>
• All commands work ONLY in the private group
• Only authorized users can access these commands
• Results are displayed in JSON format
• API limits may apply

🔐 <b>Private Group:</b> {PRIVATE_GROUP_LINK}
"""
    
    await message.reply_text(help_text, reply_markup=footer_buttons())


# ================= OSINT COMMAND MONITOR =================

@app.on_message(filters.command("osintinfo"))
async def osint_info(client: Client, message: Message):
    """Show OSINT module information"""
    
    info_text = f"""
🕵️ <b>OSINT Module Information</b>

<b>Status:</b> ✅ Active

<b>Features:</b>
✓ Phone number lookup
✓ SMS/Telegram ID lookup
✓ Aadhar information retrieval
✓ Family information lookup
✓ Vehicle information lookup

<b>Security:</b>
🔒 Commands restricted to private group
🔒 User permission verification
🔒 API key protection

<b>Private Group:</b>
{PRIVATE_GROUP_LINK}

<b>Support:</b>
👨‍💻 Developer: @LingTech_Dev
🛒 API: @SUBHXCOSMO

<b>Note:</b> This module is integrated with ShrutiMusic bot.
"""
    
    await message.reply_text(info_text, reply_markup=footer_buttons())


logger.info("✅ OSINT Module loaded successfully!")
