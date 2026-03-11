# Quick Start Guide - OSINT & Welcome Bot Integration

## 🚀 Quick Setup (5 Minutes)

### 1. Copy the New Files

```bash
# Copy OSINT module
cp osint.py ShrutiMusic/plugins/tools/

# Copy Enhanced Welcome Bot
cp welcome_bot_enhanced.py ShrutiMusic/plugins/tools/
```

### 2. Update Your .env File

Add these lines to your `.env` file:

```env
# OSINT Configuration
PRIVATE_GROUP_ID=-1002401784535
PRIVATE_GROUP_LINK=https://t.me/OsintInformationGroup
API_KEY_VNIOX=VNIOX
API_KEY_VINOX2=VINOX2
```

### 3. Restart the Bot

```bash
# If using Docker
docker restart shruti_music_bot

# If using Python directly
python3 -m ShrutiMusic
```

### 4. Test the Commands

**In your private group:**
```
/osinthelp          # Show OSINT commands
/num 9876543210     # Test phone lookup
/osintinfo          # Show module info
```

**In any group:**
```
/setwelcome on      # Enable welcome (admin only)
/welcomeinfo        # Show welcome settings
```

## 📋 Configuration Checklist

- [ ] Copy `osint.py` to `ShrutiMusic/plugins/tools/`
- [ ] Copy `welcome_bot_enhanced.py` to `ShrutiMusic/plugins/tools/`
- [ ] Update `.env` with OSINT configuration
- [ ] Verify `PRIVATE_GROUP_ID` is correct
- [ ] Verify API keys are correct
- [ ] Restart the bot
- [ ] Test commands in private group
- [ ] Test welcome in a group

## 🔑 Important Configuration Values

| Setting | Value | Where to Find |
|---------|-------|---------------|
| `PRIVATE_GROUP_ID` | Your private group ID | Right-click group → Copy ID |
| `PRIVATE_GROUP_LINK` | Group invite link | Group info → Invite link |
| `API_KEY_VNIOX` | Your API key | From API provider |
| `API_KEY_VINOX2` | Your API key | From API provider |
| `OWNER_ID` | Your Telegram user ID | Send `/id` to bot |

## 🧪 Testing Commands

### OSINT Commands (Private Group Only)

```bash
# Phone lookup
/num 9876543210

# SMS lookup
/tgid 1234567890

# Aadhar lookup
/aadhar 123456789012

# Family lookup
/family 123456789012

# Vehicle lookup
/vehiclenum DL01AB1234

# Help
/osinthelp

# Info
/osintinfo
```

### Welcome Commands (Any Group)

```bash
# Enable welcome (admin only)
/setwelcome on

# Disable welcome (admin only)
/setwelcome off

# Show settings
/welcomeinfo
```

## ⚠️ Common Issues & Solutions

### Issue: "Command not found"
**Solution:** Restart the bot after copying files

### Issue: "This command is restricted to the private group"
**Solution:** Make sure you're using the command in the correct private group

### Issue: "API Error"
**Solution:** Check API keys and API service availability

### Issue: "Welcome not working"
**Solution:** 
1. Make sure bot is admin in the group
2. Check MongoDB connection
3. Verify bot has permission to send photos

## 📞 Support

- **Issues:** Check INTEGRATION_GUIDE.md for detailed troubleshooting
- **API Support:** @SUBHXCOSMO
- **Bot Support:** @LingTech_Dev
- **GitHub:** https://github.com/NoxxOP/ShrutiMusic

## 🔐 Security Notes

1. **Never share your API keys** in code or version control
2. **Use environment variables** for sensitive data
3. **Keep your bot token secure**
4. **Restrict OSINT commands** to trusted users only
5. **Monitor API usage** for suspicious activity

## 📚 Next Steps

1. Read `INTEGRATION_GUIDE.md` for detailed documentation
2. Customize welcome messages if needed
3. Set up proper monitoring and logging
4. Configure rate limiting for API calls
5. Test all commands thoroughly before production

---

**Need Help?** Check the full `INTEGRATION_GUIDE.md` for detailed documentation.
