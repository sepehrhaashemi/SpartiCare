from app.bot import create_bot
from app.handlers import register_handlers
from app.database.models import create_tables


def main():

    create_tables()

    app = create_bot()

    register_handlers(app)

    print("SpartiCare is running...")

    app.run_polling()


if __name__ == "__main__":
    main()