import logging

from fastapi import FastAPI, HTTPException

from app.config import settings
from app.schemas import LinkAnalysisRequest

from app.services.analysis_service import (
    perform_link_analysis,
    AnalysisServiceError,
)

from app.services.website_extractor import WebsiteExtractionError
from app.services.llm_service import LLMServiceError
from app.services.competitor_service import CompetitorResearchError
from app.utils.validators import URLValidationError


# -----------------------------------------
# LOGGING
# -----------------------------------------

logger = logging.getLogger(__name__)


# -----------------------------------------
# FASTAPI APPLICATION
# -----------------------------------------

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="AI-powered website link analysis API",
)


# -----------------------------------------
# HOME ENDPOINT
# -----------------------------------------

@app.get("/")
async def home():
    return {
        "message": "AI-Powered Website Link Analysis API",
        "status": "running",
    }


# -----------------------------------------
# WEBSITE LINK ANALYSIS ENDPOINT
# -----------------------------------------

@app.post(
    "/link-analysis",
    responses={
        422: {
            "description": "Invalid or disallowed URL."
        },
        502: {
            "description": (
                "Website crawling or external AI service failed."
            )
        },
        500: {
            "description": "Internal analysis error."
        },
    },
)
async def link_analysis(request: LinkAnalysisRequest):

    try:
        result = await perform_link_analysis(
            str(request.url)
        )

        return result

    # -------------------------------------
    # INVALID OR DISALLOWED URL
    # -------------------------------------

    except URLValidationError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error),
        ) from error

    # -------------------------------------
    # WEBSITE CRAWLING / ACCESS ERROR
    # -------------------------------------

    except WebsiteExtractionError:
        logger.exception("Website extraction failed.")

        raise HTTPException(
            status_code=502,
            detail="Unable to access or extract content from the website.",
        )

    # -------------------------------------
    # GEMINI ANALYSIS ERROR
    # -------------------------------------

    except LLMServiceError:
        logger.exception("Gemini website analysis failed.")

        raise HTTPException(
            status_code=502,
            detail="Website analysis service is temporarily unavailable.",
        )

    # -------------------------------------
    # COMPETITOR RESEARCH ERROR
    # -------------------------------------

    except CompetitorResearchError:
        logger.exception("Competitor research failed.")

        raise HTTPException(
            status_code=502,
            detail="Competitor research service is temporarily unavailable.",
        )

    # -------------------------------------
    # COMPLETE ANALYSIS ERROR
    # -------------------------------------

    except AnalysisServiceError:
        logger.exception("Website link analysis failed.")

        raise HTTPException(
            status_code=500,
            detail="Unable to complete website analysis.",
        )

    # -------------------------------------
    # UNEXPECTED ERROR
    # -------------------------------------

    except Exception:
        logger.exception("Unexpected error during link analysis.")

        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred.",
        )