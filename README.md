

# AI-Powered Website Link Analysis API

A Python FastAPI application that analyzes a submitted website URL and generates structured business, competitor, SEO, search-query, service, and target-audience insights using an LLM.

The application extracts readable website content, processes it using **Google Gemini 2.5 Flash**, and returns an AI-generated analysis as JSON.

## Live Demo

| Resource | Link |
|---|---|
| Live API | https://ai-link-analysis-1cwv.onrender.com/ |
| Swagger API Documentation | https://ai-link-analysis-1cwv.onrender.com/docs |
| Analysis Endpoint | `POST /link-analysis` |
| GitHub Repository | https://github.com/ragasudhasel/ai-link-analysis |
| Actual Sample Response | [View sample JSON](docs/sample-response.json) |

## Features

- **Website URL validation:** Validates submitted URLs and blocks invalid or unsafe destinations.
- **Website content extraction:** Retrieves readable content from accessible websites.
- **Brand analysis:** Generates a brand overview, business category, and product or service information.
- **Competitor research:** Identifies relevant competitors and generates comparative insights when research results are available.
- **Brand positioning:** Suggests potential advantages and opportunities to improve market positioning.
- **Target search queries:** Generates relevant search queries and suggests suitable platforms.
- **SEO recommendations:** Suggests keywords, SEO titles, meta descriptions, and supporting content.
- **Service analysis:** Identifies important services described on the submitted website.
- **Target audience analysis:** Generates potential audience segments, customer needs, and industry insights.
- **Structured JSON response:** Returns the analysis through a FastAPI endpoint.

> The API generates AI-based analysis. Competitor details, business claims, and inferred audience information may be incomplete or inaccurate and should be independently verified.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| FastAPI | REST API |
| Uvicorn | ASGI server |
| Pydantic | Request and response data validation |
| Crawl4AI | Website content extraction |
| Google Gemini 2.5 Flash | LLM-based website analysis |
| Google Search grounding | Competitor research, where available |
| Pytest | Automated testing |

## Architecture and Processing Flow

1. Receive a website URL through the API.
2. Validate the URL and reject invalid or unsafe destinations.
3. Extract readable website content.
4. Clean and prepare the extracted content for analysis.
5. Send relevant content to Gemini 2.5 Flash.
6. Perform competitor research when the research service is available.
7. Generate the requested analysis sections.
8. Return the result as structured JSON.
9. Handle extraction, validation, and external service errors.

## API Usage

### Endpoint

```http
POST https://ai-link-analysis-1cwv.onrender.com/link-analysis
```

### Request Body

```json
{
  "url": "https://www.hubspot.com/"
}
```

### Example using cURL

```bash
curl -X POST \
  "https://ai-link-analysis-1cwv.onrender.com/link-analysis" \
  -H "Content-Type: application/json" \
  -H "accept: application/json" \
  -d '{
    "url": "https://www.hubspot.com/"
  }'
```

### Test with Swagger UI

1. Open the [Swagger documentation](https://ai-link-analysis-1cwv.onrender.com/docs).
2. Find `POST /link-analysis`.
3. Select **Try it out**.
4. Enter a website URL in the request body.
5. Select **Execute** to view the JSON response.

## Analysis Sections

The API generates insights for the following areas:

### 1. Competitor and Brand Analysis

- Brand name and business overview.
- Business category and products or services.
- Relevant competitors and available comparative information.
- Potential competitor strengths and weaknesses.
- Possible brand advantages and market-positioning opportunities.

Competitor information is generated from the extracted website content and available research results. Unverified claims should not be treated as confirmed facts.

### 2. Target Search Queries

The analysis can suggest relevant queries for platforms such as:

- Google Search
- Facebook
- Instagram
- LinkedIn
- X (Twitter)

The suggestions are based on the website's business category, services, and likely customer needs. They are not search-volume or ranking measurements.

### 3. SEO Improvement

Potential recommendations include:

- Primary and secondary keywords.
- Long-tail and business-related keywords.
- Suggested SEO title.
- Suggested meta description.
- Supporting content ideas such as service pages, FAQs, and blog topics.

### 4. Top Services

The API identifies important services from the website content where possible and may provide:

- Service name and description.
- Relevant industry and customer type.
- Main customer benefit.

Inferred services or recommendations should be treated as suggestions rather than verified offerings.

### 5. Target Audience Identification

The analysis may include:

- Primary and secondary audience segments.
- Industry and business types.
- Customer profiles and needs.
- Geographic focus when supported by the available content.
- Potential audience segments for marketing.

## LLM Platform and Model Research

The project uses **Google Gemini 2.5 Flash** for website analysis. The following comparison uses published standard API token rates as a cost reference.

The comparison is not a benchmark of these models on this project. Response speed and accuracy depend on the prompt, website content, model configuration, and external services.

### Model Comparison

| Provider | Model | Input cost per 1M tokens | Output cost per 1M tokens | Assessment for this application |
|---|---|---:|---:|---|
| Google | Gemini 2.5 Flash | $0.30 | $2.50 | Selected for the project; cost-conscious analysis with a large context window |
| OpenAI | GPT-4.1 mini | $0.40 | $1.60 | Alternative for structured outputs and instruction-following tasks |
| Anthropic | Claude Haiku 4.5 | $1.00 | $5.00 | Alternative to evaluate for quality and response speed |

Prices are in USD and are based on published standard token rates. Pricing and model availability can change. Refer to the providers' official pricing pages:

- [Google Gemini API Pricing](https://ai.google.dev/gemini-api/docs/pricing)
- [OpenAI API Pricing](https://developers.openai.com/api/docs/pricing)
- [Anthropic API Pricing](https://docs.anthropic.com/en/docs/about-claude/models)

### Illustrative Cost per Website Analysis

For a simple example with **10,000 input tokens** and **2,000 output tokens** in one LLM call:

| Model | Input cost | Output cost | Estimated total |
|---|---:|---:|---:|
| Gemini 2.5 Flash | $0.003 | $0.005 | $0.008 |
| GPT-4.1 mini | $0.004 | $0.0032 | $0.0072 |
| Claude Haiku 4.5 | $0.010 | $0.010 | $0.020 |

This is an illustrative calculation, not a measured cost for a live API request. It assumes one LLM call and excludes additional model calls, search-grounding charges, hosting, and other services.

### Cost Calculation

For a single LLM call:

```text
Estimated LLM cost =
(input tokens / 1,000,000 × input price per 1M tokens)
+ (output tokens / 1,000,000 × output price per 1M tokens)
```

For a request that makes multiple model calls, calculate the cost of each call and add them together. The exact cost of analyzing a website depends on the actual input and output token usage and the number of external calls.

### Why Gemini 2.5 Flash Was Selected

Gemini 2.5 Flash was selected as a practical choice for this project because:

- **Cost:** Its published standard text-token rates are suitable for experimenting with repeated website-analysis requests.
- **Context capacity:** Its large context window can support processing substantial extracted website content, subject to the model's limits.
- **Google ecosystem:** Gemini API can be used alongside Google Search grounding for research workflows where available.
- **Integration:** The model can be called from the Python backend and its result returned through FastAPI.
- **Iteration:** Token-based pricing makes it possible to estimate usage after measuring input and output tokens.

This selection is a practical implementation choice, not a claim that Gemini is the most accurate or fastest model for every workload.

### Speed and Accuracy Evaluation

No controlled speed or accuracy benchmark has been conducted for this project. Therefore, no exact latency or accuracy score is claimed.

A proper comparison would use the same set of websites, prompts, and output requirements across models, then measure:

- Response latency across repeated requests.
- Valid JSON response rate.
- Factual correctness of brand and competitor information.
- Relevance of SEO and audience recommendations.
- Input and output token usage.
- Total cost per completed analysis.

### Cost Optimization

Potential improvements include:

- Remove navigation, scripts, repeated text, and irrelevant HTML before sending content to the LLM.
- Limit extracted content to relevant sections.
- Avoid repeated LLM calls when one structured request is sufficient.
- Measure token usage for each request.
- Cache analysis results for unchanged website content where appropriate.
- Use smaller models for simpler tasks if evaluation shows acceptable quality.
- Track Google Search grounding usage separately from LLM token costs.

## Actual API Response

The sample response was generated by testing the deployed API with the HubSpot homepage.

- **Test URL:** https://www.hubspot.com/
- **Endpoint:** `POST /link-analysis`
- **Sample JSON:** [View the actual response](docs/sample-response.json)

The sample file contains the response returned by the deployed API for this test. It is an example of the application's output, not an independent verification of every generated claim.

## Project Structure

```text
ai-link-analysis/
├── app/
│   ├── config.py
│   ├── main.py
│   ├── schemas.py
│   ├── services/
│   │   ├── analysis_service.py
│   │   ├── competitor_service.py
│   │   ├── llm_service.py
│   │   └── website_extractor.py
│   └── utils/
│       └── validators.py
├── tests/
│   └── test_link_analysis.py
├── docs/
│   └── sample-response.json
├── .env.example
├── .gitignore
├── requirements.txt
├── run.py
└── README.md
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/ragasudhasel/ai-link-analysis.git
cd ai-link-analysis
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Keep your API key private. Do not commit the `.env` file to GitHub.

### 5. Start the API

```bash
python run.py
```

Alternatively, run Uvicorn directly:

```bash
uvicorn app.main:app --host 127.0.0.1 --port 4000 --reload
```

Open the local API documentation:

```text
http://127.0.0.1:4000/docs
```

## Run Tests

From the project root, activate the virtual environment and run:

```bash
pytest -q
```

## Environment Variables

| Variable | Description |
|---|---|
| `GEMINI_API_KEY` | API key used for Gemini-powered analysis |

The application requires a valid API key for AI analysis. External API availability, rate limits, and website accessibility may affect individual requests.

## Error Handling

The API handles potential failures such as:

- Invalid or unsafe URLs.
- Websites that cannot be accessed or extracted.
- External AI or research service errors.
- API rate limits or temporary service unavailability.

An external service failure does not necessarily mean the submitted website URL is invalid. Retry transient service failures later.

## Limitations

- Analysis quality depends on the content that can be extracted from the submitted website.
- Some websites may block automated access or provide limited readable content.
- Competitor research and generated business claims may be incomplete or inaccurate.
- AI-generated search queries are suggestions, not measured search-volume or ranking data.
- The exact per-request cost depends on token usage and additional external calls.
- External AI and search services may experience outages or rate limits.
- The API is an analysis aid; generated results should be reviewed before business decisions.

## Future Improvements

- Track input and output token usage to estimate cost per request.
- Add stronger validation and evidence references for generated claims.
- Improve extraction for websites with dynamic content.
- Add caching and request-level observability.
- Expand automated tests for extraction failures and external service errors.
- Benchmark alternative models using the same website set and evaluation criteria.

## Author

**Ragasudha S.S.**

- [LinkedIn](https://linkedin.com/in/ragasudha-selvaraj)
- [GitHub](https://github.com/ragasudhasel)
- [Portfolio](https://ragasudhasel.github.io/portfolio/)

