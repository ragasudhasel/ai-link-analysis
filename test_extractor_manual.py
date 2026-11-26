
import asyncio

from app.services.website_extractor import (
    extract_website_content,
    WebsiteExtractionError,
)


async def main():

    url = "https://example.com"

    try:
        result = await extract_website_content(url)

        print("\n--- WEBSITE DETAILS ---")
        print("URL:", result["url"])
        print("Title:", result["title"])
        print("Content Length:", result["content_length"])
        print("Success:", result["success"])

        print("\n--- EXTRACTED CONTENT ---")
        print(result["content"][:1000])

    except WebsiteExtractionError as error:
        print("Extraction failed:", error)


if __name__ == "__main__":
    asyncio.run(main())
