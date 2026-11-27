from app.services.website_extractor import (
    extract_website_content,
    WebsiteExtractionError,
)

from app.services.llm_service import (
    analyze_website_content,
    LLMServiceError,
)

from app.services.competitor_service import (
    research_competitors,
    CompetitorResearchError,
)

from app.utils.validators import URLValidationError


class AnalysisServiceError(Exception):
    """Raised when the complete analysis process fails."""
    pass


async def perform_link_analysis(url: str):

    try:
        # STEP 1: Extract website content
        website_data = await extract_website_content(url)

        # STEP 2: Analyze website using Gemini
        analysis_result = await analyze_website_content(
            website_data["content"]
        )

        # STEP 3: Research competitors
        competitor_warning = None

        try:
            competitors = await research_competitors(
                brand_name=analysis_result.brand_name,
                brand_category=analysis_result.category,
                brand_overview=analysis_result.brand_overview,
            )

            analysis_result.competitors = competitors

        except CompetitorResearchError as error:
            # Keep the main analysis even if competitor research fails
            analysis_result.competitors = []

            competitor_warning = (
                "Competitor research is temporarily unavailable. "
                "Other analysis sections were completed."
            )

            # Log the detailed error in Render logs for debugging
            print(
                f"Competitor research warning: {type(error).__name__}: {error} "
                f"| cause: {repr(error.__cause__)}"
            )

        # STEP 4: Return complete analysis
        return {
            "website": {
                "url": website_data["url"],
                "title": website_data["title"],
                "content_length": website_data["content_length"],
            },
            "analysis": analysis_result.model_dump(),
            "warnings": (
                [competitor_warning]
                if competitor_warning
                else []
            ),
        }

    except (
        URLValidationError,
        WebsiteExtractionError,
        LLMServiceError,
    ):
        # Preserve known errors so main.py can return the correct status code
        raise

    except Exception as error:
        raise AnalysisServiceError(
            f"Link analysis failed: {str(error)}"
        ) from error