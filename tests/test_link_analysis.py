from fastapi.testclient import TestClient

from app.main import app
from app.services.analysis_service import AnalysisServiceError
from app.services.website_extractor import WebsiteExtractionError
from app.services.llm_service import LLMServiceError
from app.services.competitor_service import CompetitorResearchError
import app.main as main_module


client = TestClient(app)


# -----------------------------------------
# HOME ENDPOINT
# -----------------------------------------

def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "AI-Powered Website Link Analysis API",
        "status": "running",
    }


# -----------------------------------------
# SUCCESSFUL LINK ANALYSIS
# -----------------------------------------

def test_link_analysis_success(monkeypatch):
    async def mock_perform_link_analysis(url):
        return {
            "website": {
                "url": url,
                "title": "Example Website",
                "content_length": 100,
            },
            "analysis": {
                "brand_summary": "Example summary",
            },
            "search_queries": [
                "query 1",
                "query 2",
                "query 3",
                "query 4",
                "query 5",
            ],
            "competitors": [],
            "warnings": [],
        }

    monkeypatch.setattr(
        main_module,
        "perform_link_analysis",
        mock_perform_link_analysis,
    )

    response = client.post(
        "/link-analysis",
        json={"url": "https://example.com/"},
    )

    assert response.status_code == 200
    assert response.json()["website"]["url"] == "https://example.com/"


# -----------------------------------------
# WEBSITE EXTRACTION ERROR
# -----------------------------------------

def test_website_extraction_error_returns_502(monkeypatch):
    async def mock_perform_link_analysis(url):
        raise WebsiteExtractionError("Website crawling failed.")

    monkeypatch.setattr(
        main_module,
        "perform_link_analysis",
        mock_perform_link_analysis,
    )

    response = client.post(
        "/link-analysis",
        json={"url": "https://example.com/"},
    )

    assert response.status_code == 502
    assert response.json()["detail"] == (
        "Unable to access or extract content from the website."
    )


# -----------------------------------------
# GEMINI ANALYSIS ERROR
# -----------------------------------------

def test_llm_error_returns_502(monkeypatch):
    async def mock_perform_link_analysis(url):
        raise LLMServiceError("Gemini analysis failed.")

    monkeypatch.setattr(
        main_module,
        "perform_link_analysis",
        mock_perform_link_analysis,
    )

    response = client.post(
        "/link-analysis",
        json={"url": "https://example.com/"},
    )

    assert response.status_code == 502
    assert response.json()["detail"] == (
        "Website analysis service is temporarily unavailable."
    )


# -----------------------------------------
# COMPETITOR RESEARCH ERROR
# -----------------------------------------

def test_competitor_research_error_returns_502(monkeypatch):
    async def mock_perform_link_analysis(url):
        raise CompetitorResearchError("Competitor research failed.")

    monkeypatch.setattr(
        main_module,
        "perform_link_analysis",
        mock_perform_link_analysis,
    )

    response = client.post(
        "/link-analysis",
        json={"url": "https://example.com/"},
    )

    assert response.status_code == 502
    assert response.json()["detail"] == (
        "Competitor research service is temporarily unavailable."
    )


# -----------------------------------------
# COMPLETE ANALYSIS ERROR
# -----------------------------------------

def test_analysis_service_error_returns_500(monkeypatch):
    async def mock_perform_link_analysis(url):
        raise AnalysisServiceError("Analysis workflow failed.")

    monkeypatch.setattr(
        main_module,
        "perform_link_analysis",
        mock_perform_link_analysis,
    )

    response = client.post(
        "/link-analysis",
        json={"url": "https://example.com/"},
    )

    assert response.status_code == 500
    assert response.json()["detail"] == (
        "Unable to complete website analysis."
    )


# -----------------------------------------
# UNEXPECTED ERROR
# -----------------------------------------

def test_unexpected_error_returns_500(monkeypatch):
    async def mock_perform_link_analysis(url):
        raise RuntimeError("Unexpected internal error")

    monkeypatch.setattr(
        main_module,
        "perform_link_analysis",
        mock_perform_link_analysis,
    )

    response = client.post(
        "/link-analysis",
        json={"url": "https://example.com/"},
    )

    assert response.status_code == 500
    assert response.json()["detail"] == "An unexpected error occurred."