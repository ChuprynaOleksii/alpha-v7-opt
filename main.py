from telegram_bot import start_bot
from diagnostics import check_system_health
from logger import setup_logger

logger = setup_logger()

def main():
    logger.info("🔁 Ініціалізація бота...")
    check_system_health()
    start_bot()

if __name__ == "__main__":
    main()