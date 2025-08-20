from typing import List, Dict, Optional, Any
from pydantic import BaseModel, Field

# Pydantic Models for Data Structuring

class ProductPerformanceMetrics(BaseModel):
    """Advanced metrics for product performance analysis"""
    sales_rank: Optional[int] = Field(None, description="Product sales ranking in category")
    review_velocity: Optional[float] = Field(None, description="Rate of new reviews per month")
    price_history: Optional[List[Dict[str, Any]]] = Field(default_factory=list, description="Historical pricing data")
    conversion_indicators: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Signals indicating high conversion potential")
    seasonal_trends: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Seasonal performance patterns")

class CompetitorAdIntelligence(BaseModel):
    """Intelligence gathered from competitor advertising strategies"""
    ad_copy_themes: List[str] = Field(default_factory=list, description="Common themes in competitor ad copy")
    pricing_strategies: Dict[str, Any] = Field(default_factory=dict, description="Competitor pricing and promotion patterns")
    visual_patterns: List[str] = Field(default_factory=list, description="Visual elements commonly used by competitors")
    target_keywords: List[str] = Field(default_factory=list, description="Keywords competitors are likely targeting")
    unique_selling_points: List[str] = Field(default_factory=list, description="USPs highlighted by competitors")

class ProductData(BaseModel):
    """Comprehensive product data model for ad optimization"""
    title: str = Field(..., description="Product title")
    price: Optional[str] = Field(None, description="Current price with currency")
    category: Optional[str] = Field(None, description="Product category")
    brand: Optional[str] = Field(None, description="Product brand")
    rating: Optional[float] = Field(None, description="Average customer rating")
    review_count: Optional[int] = Field(None, description="Total number of reviews")
    performance_metrics: Optional[ProductPerformanceMetrics] = Field(None, description="Advanced performance metrics")
    key_features: List[str] = Field(default_factory=list, description="Primary product features")
    benefits: List[str] = Field(default_factory=list, description="Customer benefits derived from features")
    use_cases: List[str] = Field(default_factory=list, description="Primary use cases and applications")
    target_demographics: List[str] = Field(default_factory=list, description="Likely target customer segments")
    images: List[str] = Field(default_factory=list, description="Product image URLs")
    product_url: str = Field(..., description="Source product URL")
    scraped_timestamp: Optional[str] = Field(None, description="When data was collected")

class WinningAdConcept(BaseModel):
    """Model for high-converting ad concepts based on market intelligence"""
    concept_id: str = Field(..., description="Unique identifier for tracking performance")
    concept_name: str = Field(..., description="Descriptive name for the ad concept")
    hook_strategy: str = Field(..., description="Primary attention-grabbing strategy")
    pain_point_addressed: str = Field(..., description="Specific customer pain point this ad addresses")
    value_proposition: str = Field(..., description="Clear value proposition communicated")
    headlines: List[str] = Field(..., min_length=3, description="Multiple headline variations for A/B testing")
    descriptions: List[str] = Field(..., min_length=2, description="Product descriptions optimized for conversion")
    call_to_actions: List[str] = Field(..., min_length=3, description="Strong, action-oriented CTAs")
    amazon_keywords: List[str] = Field(default_factory=list, description="Keywords optimized for Amazon search")
    walmart_keywords: List[str] = Field(default_factory=list, description="Keywords optimized for Walmart search")
    image_requirements: List[str] = Field(default_factory=list, description="Specific image requirements for this concept")
    predicted_ctr: Optional[float] = Field(None, description="Predicted click-through rate")
    target_audience_match: float = Field(..., description="Alignment score with target audience (0-1)")
    competition_differentiation: float = Field(..., description="How well this differentiates from competitors (0-1)")

class ComprehensiveCompetitorAnalysis(BaseModel):
    """Advanced competitor analysis for ad strategy"""
    total_competitors_analyzed: int = Field(..., description="Number of competitors analyzed")
    market_leaders: List[Dict[str, Any]] = Field(default_factory=list, description="Top performing competitors")
    pricing_analysis: Dict[str, Any] = Field(default_factory=dict, description="Competitive pricing insights")
    ad_intelligence: CompetitorAdIntelligence = Field(..., description="Advertising intelligence gathered")
    market_gaps: List[str] = Field(default_factory=list, description="Identified opportunities in the market")
    threat_level: str = Field(..., description="Overall competitive threat assessment")

class ProfessionalAdStrategy(BaseModel):
    """Comprehensive advertising strategy output"""
    product_name: str = Field(..., description="Product name for campaign")
    campaign_objectives: List[str] = Field(..., description="Primary campaign goals")
    market_analysis_summary: str = Field(..., description="Executive summary of market analysis")
    competitive_advantages: List[str] = Field(..., description="Key competitive advantages to leverage")
    winning_concepts: List[WinningAdConcept] = Field(..., min_length=3, max_length=5, description="3-5 winning ad concepts ready for deployment")
    budget_recommendations: Dict[str, Any] = Field(default_factory=dict, description="Budget allocation recommendations")
    targeting_strategy: Dict[str, Any] = Field(default_factory=dict, description="Audience targeting recommendations")
    optimization_roadmap: List[str] = Field(default_factory=list, description="Step-by-step optimization plan")
    success_kpis: List[str] = Field(default_factory=list, description="Key performance indicators to track")

class ImageStyleGuidelines(BaseModel):
    """Style guidelines for different image types"""
    lighting: str = Field(..., description="Lighting setup and mood")
    composition: str = Field(..., description="Composition rules and framing")
    color_palette: List[str] = Field(default_factory=list, description="Recommended color schemes")
    background_style: str = Field(..., description="Background treatment and environment")
    product_positioning: str = Field(..., description="How to position the product in frame")
    mood_and_tone: str = Field(..., description="Overall emotional tone and atmosphere")

class PlatformImageRequirements(BaseModel):
    """Platform-specific image requirements and constraints"""
    aspect_ratios: List[str] = Field(default_factory=list, description="Required aspect ratios")
    minimum_resolution: str = Field(..., description="Minimum image resolution")
    file_formats: List[str] = Field(default_factory=list, description="Accepted file formats")
    text_overlay_limits: str = Field(..., description="Text overlay restrictions")
    background_requirements: str = Field(..., description="Background color/style requirements")
    compliance_notes: List[str] = Field(default_factory=list, description="Platform compliance guidelines")

class DetailedImagePrompt(BaseModel):
    """Comprehensive image generation prompt"""
    prompt_id: str = Field(..., description="Unique identifier for tracking")
    prompt_name: str = Field(..., description="Descriptive name for the prompt")
    image_type: str = Field(..., description="Type of image (hero, lifestyle, detail, etc.)")
    main_prompt: str = Field(..., min_length=100, description="Detailed main image generation prompt")
    negative_prompt: str = Field(..., description="Elements to avoid in the image")
    style_modifiers: List[str] = Field(default_factory=list, description="Style and quality modifiers")
    recommended_dimensions: str = Field(..., description="Recommended image dimensions")
    quality_parameters: Dict[str, Any] = Field(default_factory=dict, description="Quality and rendering parameters")
    platform_compliance: Dict[str, bool] = Field(default_factory=dict, description="Compliance with platform requirements")
    conversion_optimization: List[str] = Field(default_factory=list, description="Elements optimized for conversion")
    aligned_concepts: List[str] = Field(default_factory=list, description="Which winning concepts this supports")
    target_audience_appeal: str = Field(..., description="How this appeals to target audience")

class CovertImageStrategy(BaseModel):
    """Strategy for covert/stealth marketing images"""
    stealth_approach: str = Field(..., description="Primary stealth marketing approach")
    subtle_branding: str = Field(..., description="How to incorporate subtle brand elements")
    lifestyle_integration: str = Field(..., description="Natural lifestyle integration strategy")
    authenticity_factors: List[str] = Field(default_factory=list, description="Elements that create authentic feel")
    viral_potential: str = Field(..., description="Elements designed for organic sharing")

class ComprehensiveImagePromptStrategy(BaseModel):
    """Complete image prompt generation output"""
    product_name: str = Field(..., description="Product name for reference")
    analysis_summary: str = Field(..., description="Summary of product and concept analysis")
    professional_prompts: List[DetailedImagePrompt] = Field(..., min_length=3, description="Professional platform-compliant image prompts")
    covert_prompts: List[DetailedImagePrompt] = Field(..., min_length=2, description="Covert marketing image prompts")
    covert_strategy: CovertImageStrategy = Field(..., description="Overall covert marketing strategy")
    amazon_requirements: Optional[PlatformImageRequirements] = Field(..., description="Amazon-specific image requirements")
    walmart_requirements: Optional[PlatformImageRequirements] = Field(..., description="Walmart-specific image requirements")
    style_guidelines: Optional[ImageStyleGuidelines] = Field(..., description="Overall style guidelines")
    prompt_usage_guide: List[str] = Field(default_factory=list, description="How to use these prompts effectively")
    a_b_testing_variations: Optional[List[str]] = Field(default_factory=list, description="Variations for A/B testing")

class Ad(BaseModel):
    """Defines the structure for a single ad within an ad group."""
    headline: Optional[str] = Field(None, description="The headline for the ad.")
    description: Optional[str] = Field(None, description="The description for the ad.")
    ASINs: Optional[List[str]] = Field(default_factory=list, description="List of ASINs for product targeting ads.")
    SKUs: Optional[List[str]] = Field(default_factory=list, description="List of SKUs for product targeting ads.")

class AdGroup(BaseModel):
    ad_group_name: str
    keywords: List[Dict[str, Any]]
    ads: List[Ad]
    targeting_notes: Optional[str] = None

class CampaignStructure(BaseModel):
    campaign_name: str
    platform: str
    campaign_type: str
    budget: float
    budget_type: str
    start_date: str
    end_date: Optional[str] = None
    bidding_strategy: str
    ad_groups: List[AdGroup]
    campaign_notes: Optional[str] = None

class CampaignSetupPlan(BaseModel):
    product_name: str
    plan_generated_for_platforms: List[str]
    campaigns: List[CampaignStructure]
    overall_notes_and_recommendations: str
