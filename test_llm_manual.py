
import asyncio

from app.services.llm_service import (
    analyze_website_content,
    LLMServiceError,
)


async def main():

    sample_content = """
    GreenLeaf Digital is a digital marketing company.

    It provides:
    - SEO services
    - Social media marketing
    - Website development

    The company helps small and medium businesses
    improve their online presence.
    """

    try:
        result = await analyze_website_content(sample_content)

        print("\n--- GEMINI ANALYSIS ---")
        print(result.model_dump_json(indent=2))

    except LLMServiceError as error:
        print("LLM Error:", error)


if __name__ == "__main__":
    asyncio.run(main())
