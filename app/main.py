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

logging.basicConfig(level=logging.INFO)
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
        logger.warning("URL validation failed: %s", error)

        raise HTTPException(
            status_code=422,
            detail=str(error),
        ) from error

    # -------------------------------------
    # WEBSITE CRAWLING / ACCESS ERROR
    # -------------------------------------

    except WebsiteExtractionError as error:
        logger.exception(
            "Website extraction failed: %s",
            error,
        )

        raise HTTPException(
            status_code=502,
            detail=f"Website extraction failed: {error}",
        ) from error

    # -------------------------------------
    # GEMINI ANALYSIS ERROR
    # -------------------------------------

    except LLMServiceError as error:
        logger.exception(
            "Gemini website analysis failed: %s",
            error,
        )

        raise HTTPException(
            status_code=502,
            detail=f"Website analysis service failed: {error}",
        ) from error

    # -------------------------------------
    # COMPETITOR RESEARCH ERROR
    # -------------------------------------

    except CompetitorResearchError as error:
        logger.exception(
            "Competitor research failed: %s",
            error,
        )

        raise HTTPException(
            status_code=502,
            detail=f"Competitor research failed: {error}",
        ) from error

    # -------------------------------------
    # COMPLETE ANALYSIS ERROR
    # -------------------------------------

    except AnalysisServiceError as error:
        logger.exception(
            "Website link analysis failed: %s",
            error,
        )

        raise HTTPException(
            status_code=500,
            detail=f"Unable to complete website analysis: {error}",
        ) from error

    # -------------------------------------
    # UNEXPECTED ERROR
    # -------------------------------------

    except Exception as error:
        logger.exception(
            "Unexpected error during link analysis: %s",
            error,
        )

        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error: {error}",
        ) from error