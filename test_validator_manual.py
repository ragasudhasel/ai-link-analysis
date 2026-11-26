
import asyncio

from app.utils.validators import validate_url, URLValidationError


async def main():

    test_urls = [
        "https://example.com",
        "http://localhost:8000",
        "http://127.0.0.1",
        "http://192.168.1.1",
        "ftp://example.com",
    ]

    for url in test_urls:
        try:
            result = await validate_url(url)
            print(f"ALLOWED: {result}")

        except URLValidationError as error:
            print(f"BLOCKED: {url} -> {error}")


if __name__ == "__main__":
    asyncio.run(main())
