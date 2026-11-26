# AI-Powered Website Link Analysis API

A FastAPI application that accepts a website URL, extracts its publicly accessible content, and uses an LLM to generate structured business and marketing insights.

## Features

- Website URL validation and content extraction
- LLM-powered analysis of website content
- Brand and competitor analysis
- Target search-query suggestions for Google, Facebook, Instagram, LinkedIn, and X
- SEO keyword, title, meta-description, and content recommendations
- Top services and target-audience identification
- Structured JSON API response
- Error handling for invalid URLs, inaccessible websites, and LLM/API failures

> Competitor details and marketing recommendations are AI-generated suggestions unless supported by verified source data. Search volume and current LLM pricing are not treated as verified unless supported by an actual data source.

## Technology Stack

- Python 3
- FastAPI and Uvicorn
- Pydantic
- Crawl4AI for website content extraction
- Google Gemini API for LLM analysis
- Pytest for automated tests

## Project Structure

```text
ai-link-analysis/
├── app/
│   ├── main.py
│   ├── config.py
│   ├── schemas.py
│   ├── services/
│   │   ├── website_extractor.py
│   │   ├── llm_service.py
│   │   ├── analysis_service.py
│   │   └── competitor_service.py
│   └── utils/
│       └── validators.py
├── tests/
│   └── test_link_analysis.py
├── .env
├── .env.example
├── requirements.txt
├── run.py
├── README.md
├── test_extractor_manual.py
├── test_llm_manual.py
└── test_validator_manual.py
```

## Setup

### 1. Clone the repository

```bash
git clone <your-public-github-repository-url>
cd ai-link-analysis
```

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file from `.env.example`:

```powershell
Copy-Item .env.example .env
```

Open `.env` and fill in the required values, including the required API credential. Do not commit `.env` or expose API keys in the repository.

## Run the API

From the project root, start the application:

```bash
python run.py
```

The API runs locally at:

- **Base URL:** `http://127.0.0.1:4000`
- **API endpoint:** `POST http://127.0.0.1:4000/link-analysis`
- **Interactive API documentation:** `http://127.0.0.1:4000/docs`

## API Usage

### Request

```http
POST /link-analysis
Content-Type: application/json
```

```json
{
  "url": "https://example.com"
}
```

### cURL

```bash
curl -X POST "http://127.0.0.1:4000/link-analysis" \
  -H "Content-Type: application/json" \
  -d "{\"url\":\"https://example.com\"}"
```

### Response

The API returns a JSON response containing the submitted website details and analysis sections. This is an illustrative structure; refer to the live API response and `app/schemas.py` for the exact fields.

```json
{
  "success": true,
  "website": "https://example.com",
  "brand": {},
  "analysis": {
    "competitor_analysis": {},
    "target_search_queries": [],
    "seo_improvements": {},
    "top_services": [],
    "target_audience": {}
  }
}
```

## Analysis Sections

1. **Competitor vs. Brand Analysis** — brand overview, competitor suggestions, strengths, and opportunities.
2. **Target Search Queries** — relevant query suggestions for Google, Facebook, Instagram, LinkedIn, and X.
3. **SEO Improvements** — keyword recommendations, SEO title, meta description, and supporting content ideas.
4. **Top Services** — important services identified from website content, with relevant customer and industry information.
5. **Target Audience** — primary and secondary audiences, industries, customer needs, and marketing segments.

The quality of the analysis depends on the content that can be extracted from the submitted website and the LLM response.

## LLM Selection and Cost Considerations

The application uses Google Gemini for LLM-based website analysis. The comparison below presents candidate models from three providers. Confirm the exact Gemini model configured in `app/config.py` or `.env` before describing it as the model used by the application.

### Model and Pricing Comparison

Standard API token prices in USD per 1 million tokens. Pricing checked on **26 November 2026**.

| Provider | Candidate model | Input price | Output price | Notes |
|---|---|---:|---:|---|
| Google | Gemini 3.5 Flash-Lite | $0.30 | $2.50 | Cost-efficient candidate for high-volume tasks |
| OpenAI | GPT-5 mini | $0.25 | $2.00 | Lower token price than the other listed candidates |
| Anthropic | Claude Haiku 5.5 | $0.10* | $0.50* | Low-cost candidate for extraction and classification tasks |

\*Claude Haiku 5.5 rates shown are for prompts up to 100,000 tokens. Higher token usage has different rates. Prices are provider-listed rates and may change.

Official pricing references:

- [Google Gemini API Pricing](https://ai.google.dev/gemini-api/docs/pricing)
- [OpenAI API Pricing](https://platform.openai.com/pricing)
- [Anthropic Claude API Pricing](https://platform.claude.com/docs/en/about-claude/pricing)

### Illustrative Cost per Website Analysis

For comparison, assume one analysis uses **10,000 input tokens** and **2,000 output tokens**. This is an example workload, not measured usage from this application.

| Candidate model | Example cost per analysis |
|---|---:|
| Gemini 3.5 Flash-Lite | $0.008 |
| GPT-5 mini | $0.0065 |
| Claude Haiku 5.5 | $0.002 |

Calculation:

```text
(input_tokens × input_price + output_tokens × output_price) / 1,000,000
```

Actual cost depends on the selected model, input and output token usage, and current provider pricing. Website extraction, retries, caching, and separately billed tools may affect the total cost.

### Speed and Accuracy

Response speed and analysis accuracy have not been benchmarked across these providers in this project. Do not interpret model descriptions or token prices as measured speed or accuracy results.

A fair evaluation should run the same website URLs and prompts through each candidate, then record:

- End-to-end response time
- Whether the response follows the expected JSON schema
- Factual consistency with extracted website content
- Relevance of competitor, SEO, service, and audience suggestions
- Token usage and API cost

### Recommendation

Google Gemini is currently integrated in this project, so use the configured Gemini model as the baseline. Compare alternatives using the same test inputs before changing providers.

Choose the model that provides reliable structured JSON and useful website-specific analysis at an acceptable cost. Do not claim a model is the most accurate or fastest without testing it against the same evaluation set.

Pricing can change. Recheck the official provider pages before submitting or deploying the application.

## Error Handling and Security

- Validates the submitted URL before processing.
- Rejects invalid or unsupported URLs.
- Includes safeguards against requests to private or internal network addresses.
- Handles website extraction and LLM failures without treating them as successful analyses.
- API credentials should be stored in environment variables and excluded from source control.

## Run Tests

Run the automated test suite from the project root:

```bash
pytest -q
```

The project tests cover the implemented API and supporting logic. A successful test run does not guarantee that external websites or the LLM provider will always be available.

## Manual Test Scripts

The repository includes scripts for manually checking individual components:

```bash
python test_extractor_manual.py
python test_llm_manual.py
python test_validator_manual.py
```

These scripts may make external requests depending on their implementation and environment configuration.

## Limitations

- Some websites may block automated access or provide limited extractable content.
- Analysis results are generated from the content available to the application and may include AI-generated suggestions.
- Competitor claims, search rankings, and search volumes require independent verification.
- LLM provider availability, model names, and pricing may change.
- The application does not claim live pricing verification unless a live pricing source is explicitly integrated.

## Deployment

Deployment is not yet documented because a public deployment URL has not been added.

After deployment, replace the placeholders below:

- **Live demo:** `<your-deployed-base-url>`
- **API endpoint:** `<your-deployed-base-url>/link-analysis`
- **API documentation:** `<your-deployed-base-url>/docs`

## Repository

Add your public GitHub repository URL after publishing the project:

`<your-public-github-repository-url>`

## Security

Never publish API keys, passwords, or private credentials. Keep `.env` out of Git and commit only `.env.example` with placeholder values.

## License

Add a license if one is selected for this project.
