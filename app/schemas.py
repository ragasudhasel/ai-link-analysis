from typing import List, Optional, Literal

from pydantic import BaseModel, HttpUrl, Field


# Allowed values
SearchPlatform = Literal[
    "Google",
    "Facebook",
    "Instagram",
    "LinkedIn",
    "X",
]

SearchIntent = Literal[
    "Informational",
    "Navigational",
    "Commercial",
    "Transactional",
]

SearchRelevance = Literal[
    "High",
    "Medium",
    "Low",
]


# 1. API Request
class LinkAnalysisRequest(BaseModel):
    url: HttpUrl


# 2. Competitor Analysis
class Competitor(BaseModel):
    name: str
    website: Optional[str] = None
    strengths: List[str] = Field(default_factory=list)
    weaknesses: List[str] = Field(default_factory=list)
    market_gaps: List[str] = Field(default_factory=list)


# 3. Search Query Analysis
class SearchQuery(BaseModel):
    query: str
    platforms: List[SearchPlatform]
    intent: SearchIntent
    relevance: SearchRelevance
    target_audience: str


# 4. SEO Analysis
class SEOAnalysis(BaseModel):
    primary_keywords: List[str]
    secondary_keywords: List[str]
    long_tail_keywords: List[str]
    seo_title: str
    meta_description: str
    content_suggestions: List[str]


# 5. Services Analysis
class Service(BaseModel):
    name: str
    description: str
    industry: str
    target_customer: str
    benefits: List[str]
    is_offered_by_brand: bool


# 6. Target Audience Analysis
class Audience(BaseModel):
    segment: str
    industry: str
    business_types: List[str]
    customer_profile: str
    geography: Optional[str] = None
    needs: List[str]
    challenges: List[str]
    interests: List[str]


# 7. LLM Model Comparison
class LLMModelComparisonItem(BaseModel):
    provider: str
    model: str

    pricing: str
    speed: str
    accuracy: str
    context_window: str
    json_support: str

    estimated_input_tokens: int
    estimated_output_tokens: int
    estimated_cost: str

    fallback_strategy: str
    cost_optimization: List[str]


class LLMModelComparison(BaseModel):
    models: List[LLMModelComparisonItem]
    recommended_model: str
    recommendation_reason: str
    estimation_note: str


# 8. Complete API Response
class LinkAnalysisResponse(BaseModel):
    brand_name: str
    brand_overview: str
    category: str
    products_services: List[str]

    competitors: List[Competitor]
    brand_advantages: List[str]
    positioning_opportunities: List[str]

    target_search_queries: List[SearchQuery]
    seo_analysis: SEOAnalysis
    top_services: List[Service]
    target_audience: List[Audience]

    llm_model_comparison: LLMModelComparison