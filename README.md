# telegram_bot

A simple and lightweight Telegram bot built with Python.

## Description

telegram_bot is a basic Telegram bot that responds to commands and echoes messages. It's designed as a starting point for building more complex Telegram bots.

## Features

- Command handling (`/start`, `/help`, `/about`)
- Message echoing
- Easy to extend and customize
- Simple, clean code structure

## Prerequisites

- Python 3.7 or higher
- A Telegram account
- A bot token from [@BotFather](https://t.me/BotFather)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/Nerdblud/telegram_bot.git
cd telegram_bot
```

2. Install required dependencies:
```bash
pip install pyTelegramBotAPI
```

3. Get your bot token:
   - Open Telegram and search for `@BotFather`
   - Send `/newbot` command
   - Follow the instructions to create your bot
   - Copy the token provided

4. Configure the bot:
   - Open `telegram_bot.py`
   - Replace `'YOUR_BOT_TOKEN'` with your actual bot token

## Usage

Run the bot:
```bash
python telegram_bot.py
```

The bot will start and listen for incoming messages. To stop it, press `Ctrl+C`.

### Available Commands

- `/start` - Start the bot and see available commands
- `/help` - Get help information
- `/about` - Learn about the bot

## Development

To add new features:

1. Add new command handlers using the `@bot.message_handler()` decorator
2. Implement custom message processing logic
3. Test your changes locally before deployment

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with [pyTelegramBotAPI](https://github.com/eternnoir/pyTelegramBotAPI)
- Thanks to the Telegram Bot API team

## Support

- 🐛 [Report a bug](https://github.com/nerdblud/telegram_bot/issues)
- 💡 [Request a feature](https://github.com/nerdblud/telegram_bot/issues)
- 📖 [Read the docs](https://github.com/nerdblud/telegram_bot/wiki)

---

Made with ❤️ by Nerdblud