from core.web import manage
import asyncio

__version__ = "0.1.3a"

def main() -> int:
    manage.run()
    return 0

if __name__ == "__main__":
    main()