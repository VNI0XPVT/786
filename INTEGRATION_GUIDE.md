# ShrutiMusic Bot - OSINT & Welcome Bot Integration Guide

## Overview

This guide explains how to integrate the new OSINT commands and enhanced welcome bot modules into the ShrutiMusic bot.

## New Modules Added

### 1. **OSINT Module** (`ShrutiMusic/plugins/tools/osint.py`)
Provides Open Source Intelligence commands restricted to a private group.

**Features:**
- Phone number lookup (`/num`)
- SMS/Telegram ID lookup (`/tgid`)
- Aadhar information retrieval (`/aadhar`)
- Family information lookup (`/family`)
- Vehicle information lookup (`/vehiclenum`)
- Help command (`/osinthelp`)
- Module info (`/osintinfo`)

**Security:**
- Commands only work in the designated private group
- User permission verification (Owner/Sudoers only)
- API key protection
- Error handling and timeout management

### 2. **Enhanced Welcome Bot Module** (`ShrutiMusic/plugins/tools/welcome_bot_enhanced.py`)
Provides automatic welcome system for all groups.

**Features:**
- Automatic welcome messages for new members
- Welcome images with user information
- Customizable per-group settings
- Admin controls (`/setwelcome on|off`)
- Welcome info display (`/welcomeinfo`)
- Automatic cleanup of old messages
- Profile picture integration

## Installation & Configuration

### Step 1: Copy the New Modules

The following files have been created and should be placed in your ShrutiMusic installation:

```bash
# OSINT Module
ShrutiMusic/plugins/tools/osint.py

# Enhanced Welcome Bot
ShrutiMusic/plugins/tools/welcome_bot_enhanced.py
```

### Step 2: Update Configuration

Edit your `.env` file or `config.py` to include:

```env
# OSINT Configuration
PRIVATE_GROUP_ID=-1002401784535          # Replace with your private group ID
PRIVATE_GROUP_LINK=https://t.me/OsintInformationGroup  # Replace with your group link

# API Configuration
API_BASE_URL=http://api.subhxcosmo.in/api
API_KEY_VNIOX=VNIOX                      # Replace with your API key
API_KEY_VINOX2=VINOX2                    # Replace with your API key

# Owner and Sudoers (already in config.py)
OWNER_ID=YOUR_USER_ID
```

### Step 3: Update Database Configuration

Ensure MongoDB is properly configured in your `config.py`:

```python
MONGO_DB_URI = os.getenv("MONGO_DB_URI", None)
```

The modules will automatically create the necessary collections:
- `welcome_enhanced` - For welcome settings

### Step 4: Restart the Bot

```bash
# Stop the current bot
# Restart with your deployment method (Docker, Heroku, etc.)
python3 -m ShrutiMusic
```

## OSINT Commands Usage

### Phone Number Lookup
```
/num <10_digit_phone_number>
Example: /num 9876543210
```

**Response:** Returns mobile network information, operator details, and location data.

### SMS/Telegram ID Lookup
```
/tgid <telegram_numeric_id>
Example: /tgid 1234567890
```

**Response:** Returns SMS and mobile information associated with the ID.

### Aadhar Information
```
/aadhar <12_digit_aadhar_number>
Example: /aadhar 123456789012
```

**Response:** Returns Aadhar-linked information and details.

### Family Information
```
/family <12_digit_aadhar_number>
Example: /family 123456789012
```

**Response:** Returns family members information linked to Aadhar.

### Vehicle Information
```
/vehiclenum <vehicle_number>
Example: /vehiclenum DL01AB1234
```

**Response:** Returns vehicle registration and owner information.

### Help
```
/osinthelp
```

Shows all available OSINT commands and usage examples.

### Module Info
```
/osintinfo
```

Shows OSINT module status and information.

## Welcome Bot Commands Usage

### Enable Welcome Messages
```
/setwelcome on
```

Enables automatic welcome messages for new members in the group.

### Disable Welcome Messages
```
/setwelcome off
```

Disables automatic welcome messages for new members in the group.

### View Welcome Settings
```
/welcomeinfo
```

Shows current welcome settings and status for the group.

## Security & Permissions

### OSINT Commands
- **Restricted to:** Private group only (configured in `PRIVATE_GROUP_ID`)
- **Allowed users:** Owner and Sudoers only
- **Restriction:** Commands will not work in any other group or private chat
- **Error handling:** Returns error message if used outside private group

### Welcome Bot
- **Available in:** All groups where bot is member
- **Admin controls:** Only group admins can enable/disable welcome
- **Automatic:** Works automatically when new members join
- **Customizable:** Per-group settings stored in database

## Database Schema

### Welcome Enhanced Collection
```json
{
  "chat_id": -1002401784535,
  "disabled": false,
  "chat_title": "Group Name",
  "_id": "ObjectId"
}
```

## Troubleshooting

### OSINT Commands Not Working

1. **Check Private Group ID:**
   - Verify `PRIVATE_GROUP_ID` in `osint.py` matches your group ID
   - Bot must be admin in the private group

2. **Check API Keys:**
   - Verify `API_KEY_VNIOX` and `API_KEY_VINOX2` are correct
   - Check API service availability

3. **Check Permissions:**
   - User must be Owner or in SUDOERS list
   - User must be in the private group

### Welcome Bot Not Working

1. **Check Database:**
   - Ensure MongoDB is running and accessible
   - Check `MONGO_DB_URI` is correct

2. **Check Permissions:**
   - Bot must be admin in the group
   - Bot must have permission to send messages and photos

3. **Check Assets:**
   - Ensure `ShrutiMusic/assets/welcome.png` exists
   - Ensure font files exist in `ShrutiMusic/assets/`

## API Integration

### OSINT API Endpoints

The OSINT module uses the following API structure:

```python
# API Request Format
GET http://api.subhxcosmo.in/api?key=API_KEY&type=TYPE&term=TERM

# Supported Types
- mobile: Phone number lookup
- sms: SMS/Telegram ID lookup
- id_number: Aadhar information
- id_family: Family information
- vehicle_num: Vehicle information
```

### Error Handling

All API requests include error handling:
- Timeout handling (10 seconds)
- Connection error handling
- JSON parsing error handling
- Result truncation for large responses (max 3900 chars)

## Performance Considerations

1. **API Rate Limiting:**
   - Implement rate limiting to avoid API throttling
   - Add delays between requests if needed

2. **Database Operations:**
   - Welcome settings are cached in memory
   - Periodic cleanup of old messages

3. **Image Processing:**
   - Profile pictures are downloaded and processed
   - Temporary files are cleaned up after use

## Security Best Practices

1. **Never share API keys** in code or version control
2. **Use environment variables** for sensitive data
3. **Restrict OSINT commands** to authorized users only
4. **Monitor API usage** for suspicious activity
5. **Keep bot token secure** and rotate regularly
6. **Validate user input** before API calls

## Support & Contact

- **Developer:** @LingTech_Dev
- **API Support:** @SUBHXCOSMO
- **Bot Channel:** @ShrutiBots
- **GitHub:** https://github.com/NoxxOP/ShrutiMusic

## License

This integration maintains the original ShrutiMusic license. All modifications are provided as-is for educational and authorized use only.

---

**Last Updated:** 2025-03-11
**Version:** 1.0
