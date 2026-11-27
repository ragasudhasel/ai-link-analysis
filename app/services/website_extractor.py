
import traceback

from crawl4ai import (
    AsyncWebCrawler,
    BrowserConfig,
    CrawlerRunConfig,
    CacheMode,
)

from app.config import settings
from app.utils.validators import (
    validate_url,
    URLValidationError,
)


class WebsiteExtractionError(Exception):
    """Raised when website content extraction fails."""
    pass


async def extract_website_content(url: str) -> dict:
    """
    Validate a URL, crawl the website using Crawl4AI,
    and extract its readable Markdown content.
    """

    # STEP 1: Validate URL
    try:
        is_valid = await validate_url(url)

        if not is_valid:
            raise URLValidationError("URL validation failed.")

    except URLValidationError:
        raise

    except Exception as error:
        raise WebsiteExtractionError(
            f"URL validation error: {repr(error)}"
        ) from error

    # STEP 2: Configure browser
    try:
        browser_config = BrowserConfig(
            headless=True,
            verbose=False,
        )

        # STEP 3: Configure crawler
        crawl_config = CrawlerRunConfig(
            cache_mode=CacheMode.BYPASS,
            page_timeout=settings.CRAWL_TIMEOUT,
            word_count_threshold=10,
            excluded_tags=["nav", "footer", "aside"],
            remove_overlay_elements=True,
        )

        # STEP 4: Start crawler
        async with AsyncWebCrawler(
            config=browser_config
        ) as crawler:

            result = await crawler.arun(
                url=url,
                config=crawl_config,
            )

        # STEP 5: Check crawling result
        if not result.success:
            crawl_error = result.error_message or "Unknown crawling error"

            print("\n--- CRAWL4AI FAILED ---", flush=True)
            print(f"URL: {url}", flush=True)
            print(f"Error: {crawl_error}", flush=True)

            raise WebsiteExtractionError(
              f"Website crawling failed: {crawl_error}"
    )

        # STEP 6: Extract page metadata
        metadata = result.metadata or {}

        title = (
            metadata.get("title", "Unknown")
            if isinstance(metadata, dict)
            else "Unknown"
        )

        # STEP 7: Extract Markdown
        markdown_result = result.markdown

        if not markdown_result:
            raise WebsiteExtractionError(
                "No readable content found on the website."
            )

        # Handle both Markdown object and string output
        if isinstance(markdown_result, str):
            markdown = markdown_result
        else:
            markdown = getattr(
                markdown_result,
                "raw_markdown",
                ""
            )

        if not markdown or not markdown.strip():
            raise WebsiteExtractionError(
                "Extracted Markdown content is empty."
            )

        # STEP 8: Limit content length
        markdown = markdown[:settings.MAX_CONTENT_LENGTH]

        # STEP 9: Return structured data
        return {
            "url": url,
            "title": title,
            "content": markdown,
            "content_length": len(markdown),
            "success": True,
        }

    except WebsiteExtractionError:
        raise

    except Exception as error:
        print("\n--- WEBSITE EXTRACTION DEBUG ---")
        traceback.print_exc()

        raise WebsiteExtractionError(
            f"Website extraction error: {repr(error)}"
        ) from error
