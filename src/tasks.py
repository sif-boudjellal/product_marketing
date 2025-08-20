from crewai import Task
import os
from .schemas import ProductData, ComprehensiveCompetitorAnalysis, ProfessionalAdStrategy, ComprehensiveImagePromptStrategy, CampaignSetupPlan
from .agents import market_intelligence_agent, competitive_intelligence_agent, creative_strategy_director, performance_optimization_agent, image_prompt_generation_agent, campaign_manager_agent

from src.config import output_dir

market_intelligence_task = Task(
    description="""
    Conduct comprehensive market intelligence analysis for the product at: '{product_url}'

    Your analysis must include:
    1. Deep product data extraction (features, benefits, pricing, performance metrics)
    2. Customer sentiment analysis from reviews
    3. Market positioning assessment
    4. Identification of target demographics and use cases
    5. Performance indicators and conversion signals

    Focus on extracting insights that will directly inform high-converting ad creation.
    Analyze customer language, pain points, and motivations expressed in reviews.
    Identify seasonal trends and market dynamics affecting this product category.

    Output must strictly conform to ProductData schema with comprehensive data coverage.
    """,
    expected_output="""
    JSON object conforming to ProductData schema containing:
    - Complete product information with performance metrics
    - Detailed feature-benefit mapping
    - Target demographic insights
    - Customer sentiment analysis
    - Market positioning data
    """,
    agent=market_intelligence_agent,
    output_pydantic=ProductData,
    output_file=os.path.join(output_dir, "market_intelligence.json")
)

competitive_analysis_task = Task(
    description="""
    Perform advanced competitive intelligence analysis across specified platforms: {target_platforms}

    Your analysis must cover:
    1. Identify and analyze top {competitor_count} competitors
    2. Extract competitor advertising strategies and messaging patterns
    3. Analyze competitor pricing strategies and promotions
    4. Identify market gaps and differentiation opportunities
    5. Assess competitive threat levels and market dynamics
    6. Gather advertising intelligence (keywords, copy themes, visual patterns)

    Use search tools to find competitors, then scrape their product pages for detailed analysis.
    Look beyond just product features - analyze their marketing messaging, positioning, and customer engagement.

    Output must conform to ComprehensiveCompetitorAnalysis schema with actionable insights.
    """,
    expected_output="""
    JSON object conforming to ComprehensiveCompetitorAnalysis schema containing:
    - Detailed competitor profiles with performance metrics
    - Advertising intelligence and messaging analysis
    - Market gap identification
    - Competitive threat assessment
    - Strategic recommendations
    """,
    agent=competitive_intelligence_agent,
    context=[market_intelligence_task],
    output_pydantic=ComprehensiveCompetitorAnalysis,
    output_file=os.path.join(output_dir, "competitive_analysis.json")
)

creative_strategy_task = Task(
    description="""
    Develop {ad_concept_count} winning advertising concepts based on comprehensive market and competitive intelligence.

    Your creative strategy must include:
    1. Strategic concept development based on market insights
    2. Platform-optimized ad copy (headlines, descriptions, CTAs)
    3. Keyword optimization for Amazon and Walmart search
    4. Visual strategy and requirements
    5. Performance predictions and audience targeting
    6. Differentiation strategies vs competitors

    Each ad concept should:
    - Address specific customer pain points identified in research
    - Leverage competitive advantages discovered in analysis
    - Include multiple variations for A/B testing
    - Be optimized for platform-specific requirements
    - Have clear performance predictions and success metrics

    Create concepts that are 90-95% ready for deployment with minimal editing required.
    """,
    expected_output="""
    JSON object conforming to ProfessionalAdStrategy schema containing:
    - 3-5 winning ad concepts with complete copy variations
    - Strategic rationale for each concept
    - Platform-specific optimizations
    - Performance forecasting
    - Implementation roadmap
    """,
    agent=creative_strategy_director,
    context=[market_intelligence_task, competitive_analysis_task],
    output_pydantic=ProfessionalAdStrategy,
    output_file=os.path.join(output_dir, "creative_strategy.json")
)

optimization_review_task = Task(
    description="""
    Review and optimize the creative strategy for maximum performance potential.

    Your optimization review must include:
    1. Platform compliance verification (Amazon/Walmart guidelines)
    2. Performance potential assessment for each ad concept
    3. Keyword optimization recommendations
    4. Budget allocation strategies
    5. Testing and optimization roadmap
    6. Risk assessment and mitigation strategies

    Ensure all concepts meet platform requirements and are optimized for maximum ROI.
    Provide specific recommendations for campaign setup, bidding strategies, and performance monitoring.
    """,
    expected_output="""
    Comprehensive optimization report with:
    - Platform compliance checklist
    - Performance optimization recommendations
    - Testing strategy and success metrics
    - Implementation timeline and budget guidance
    """,
    agent=performance_optimization_agent,
    context=[creative_strategy_task],
    output_file=os.path.join(output_dir, "optimization_review.md")
)

image_prompt_generation_task = Task(
    description="""
    Generate comprehensive image prompts based on the creative strategy and product analysis.

    Using the winning ad concepts from creative_strategy_task and product data from market_intelligence_task:

    1. ANALYZE CURRENT IMAGES:
       - Extract image URLs from product data
       - Analyze current visual style and opportunities
       - Identify gaps in visual storytelling

    2. PLATFORM-COMPLIANT PROMPTS (3-5 prompts):
       - Main hero image (clean, professional, platform-compliant)
       - Lifestyle/context images showing product in use
       - Detail shots highlighting key features
       - Comparison or benefit demonstration images

    3. COVERT MARKETING PROMPTS (2-3 prompts):
       - Natural lifestyle integration images
       - Social media worthy "authentic" content
       - Subtle brand placement in natural settings
       - Viral-potential compositions

    4. PLATFORM SPECIFICATIONS:
       - Amazon image requirements (1000x1000px min, white background for main, etc.)
       - Walmart image requirements (2000x2000px min, lifestyle focus, etc.)
       - Technical specifications for each platform

    5. STRATEGIC ALIGNMENT:
       - Align each prompt with specific winning concepts
       - Ensure visual elements support ad messaging
       - Optimize for target audience identified in research

    Each prompt must be detailed enough to generate professional-quality images that:
    - Drive higher conversion rates than current images
    - Comply with platform requirements
    - Support the overall advertising strategy
    - Appeal to identified target demographics

    Create prompts that are 95% ready for AI image generation tools like Midjourney, DALL-E, or Stable Diffusion.
    """,
    expected_output="""
    JSON object conforming to ComprehensiveImagePromptStrategy schema containing:
    - 3-5 professional platform-compliant image prompts
    - 2-3 covert marketing image prompts
    - Detailed platform requirements and specifications
    - Style guidelines and implementation guidance
    - A/B testing variations and usage recommendations
    """,
    agent=image_prompt_generation_agent,
    context=[market_intelligence_task, competitive_analysis_task, creative_strategy_task],
    output_pydantic=ComprehensiveImagePromptStrategy,
    output_file=os.path.join(output_dir, "image_prompt_strategy.json")
)

campaign_setup_task = Task(
    description="""
    Using the finalized 'ProfessionalAdStrategy' (especially 'winning_ad_concepts' with their keywords and copy)
    and considering the outputs from the 'optimization_review_task', develop a detailed campaign setup plan.
    For each target platform (Amazon, Walmart) outlined in the strategy:
    1. Define specific campaigns (e.g., "Sponsored Products - Broad Match," "Sponsored Brands - Video - Top Funnel," "Walmart Display - Retargeting").
    2. Structure ad groups within these campaigns.
    3. Assign keywords (with match types and suggested starting bids if feasible based on available data).
    4. Map ad copy (headlines, descriptions) from the 'WinningAdConcepts' to the respective ad groups/ads.
    5. Specify campaign settings like budget (can be placeholder if not defined), bidding strategy, and targeting parameters.
    The output must be a JSON object strictly adhering to the 'CampaignSetupPlan' Pydantic schema.
    This plan should be practical for someone to take and implement in Amazon Advertising Console or Walmart Ad Center.
    """,
    expected_output="A JSON object compliant with 'CampaignSetupPlan' schema, providing a detailed, actionable structure for setting up ad campaigns on Amazon and Walmart.",
    agent=campaign_manager_agent,
    context=[creative_strategy_task, optimization_review_task], # Depends on ad strategy and optimization advice
    output_pydantic=CampaignSetupPlan,
    output_file=os.path.join(output_dir, "campaign_setup_plan.json")
)
