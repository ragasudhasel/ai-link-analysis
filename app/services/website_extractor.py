import logging
import traceback
import httpx
from bs4 import BeautifulSoup

from app.config import settings
from app.utils.validators import (
    validate_url,
    URLValidationError,
)

logger = logging.getLogger(__name__)


class WebsiteExtractionError(Exception):
    """Raised when website content extraction fails."""
    pass


async def extract_website_content(url: str) -> dict:
    """
    Validate a URL, fetch HTML using HTTPX, and extract
    clean structured text and metadata using BeautifulSoup.
    """

    # STEP 1: Validate URL (including SSRF protection)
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

    # STEP 2: Fetch HTML content via HTTPX
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        ),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    }

    try:
        async with httpx.AsyncClient(
            headers=headers,
            follow_redirects=True,
            timeout=15.0,
            verify=False,
        ) as client:
            response = await client.get(url)

            if response.status_code >= 400:
                raise WebsiteExtractionError(
                    f"Website returned HTTP status {response.status_code}"
                )

            html_text = response.text

    except httpx.TimeoutException as error:
        raise WebsiteExtractionError(
            f"Website request timed out: {error}"
        ) from error

    except httpx.RequestError as error:
        raise WebsiteExtractionError(
            f"Failed to connect to website: {error}"
        ) from error

    except WebsiteExtractionError:
        raise

    except Exception as error:
        raise WebsiteExtractionError(
            f"HTTP request error: {repr(error)}"
        ) from error

    # STEP 3: Parse and clean content using BeautifulSoup
    try:
        soup = BeautifulSoup(html_text, "html.parser")

        # Extract title
        title = "Unknown"
        if soup.title and soup.title.string:
            title = soup.title.string.strip()

        # Extract meta description
        meta_desc = ""
        desc_tag = soup.find("meta", attrs={"name": "description"}) or soup.find(
            "meta", attrs={"property": "og:description"}
        )
        if desc_tag and desc_tag.get("content"):
            meta_desc = desc_tag["content"].strip()

        # Remove non-content tags
        for unwanted in soup(
            ["script", "style", "nav", "footer", "header", "aside", "noscript", "svg", "iframe"]
        ):
            unwanted.decompose()

        # Extract main text
        lines = []
        if title and title != "Unknown":
            lines.append(f"# {title}")
        if meta_desc:
            lines.append(f"> Description: {meta_desc}\n")

        for element in soup.find_all(["h1", "h2", "h3", "h4", "p", "li", "article", "section"]):
            text = element.get_text(strip=True)
            if not text or len(text) < 3:
                continue

            tag_name = element.name.lower()
            if tag_name == "h1":
                lines.append(f"\n# {text}")
            elif tag_name == "h2":
                lines.append(f"\n## {text}")
            elif tag_name == "h3":
                lines.append(f"\n### {text}")
            elif tag_name == "li":
                lines.append(f"- {text}")
            else:
                lines.append(text)

        cleaned_content = "\n".join(lines).strip()

        if not cleaned_content:
            # Fallback to stripped strings if no structured elements found
            cleaned_content = " ".join(soup.stripped_strings)

        if not cleaned_content or not cleaned_content.strip():
            raise WebsiteExtractionError(
                "No readable content found on the website."
            )

        # Truncate to maximum content length
        cleaned_content = cleaned_content[: settings.MAX_CONTENT_LENGTH]

        return {
            "url": url,
            "title": title,
            "content": cleaned_content,
            "content_length": len(cleaned_content),
            "success": True,
        }

    except WebsiteExtractionError:
        raise

    except Exception as error:
        logger.exception("Website extraction parsing error: %s", error)
        traceback.print_exc()

        raise WebsiteExtractionError(
            f"Website parsing error: {repr(error)}"
        ) from error
