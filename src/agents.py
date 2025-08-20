from crewai import Agent
from crewai.tools import tool
from crewai_tools import ScrapegraphScrapeTool
from serpapi import GoogleSearch
from .config import SERP_API_KEY, SGAI_API_KEY, LLM_MODEL
from .schemas import ProductData, ComprehensiveCompetitorAnalysis, ProfessionalAdStrategy, ComprehensiveImagePromptStrategy, CampaignSetupPlan
from crewai import LLM

professional_llm = LLM(
    model=LLM_MODEL,
    temperature=0.3
)

scraper_tool = ScrapegraphScrapeTool(api_key=SGAI_API_KEY)

@tool
def ecommerce_search(
    search_query: str,
    platform: str = "amazon",
    domain: str = "amazon.com",
    pages: int = 2,
    sort_by: str = "best_sellers"
):
    """
    Advanced e-commerce search for product intelligence and competitor analysis.

    Args:
        search_query (str): Product keywords or category to search
        platform (str): Platform to search ('amazon' or 'walmart')
        domain (str): Domain to target (e.g., 'amazon.com', 'walmart.com')
        pages (int): Number of pages to retrieve for comprehensive analysis
        sort_by (str): Sorting criteria ('best_sellers', 'price_low_to_high', 'customer_rating')

    Returns:
        dict: Comprehensive search results with product data, pricing, and performance metrics
    """
    if platform.lower() == "walmart":
        params = {
            "api_key": SERP_API_KEY,
            "engine": "walmart",
            "query": search_query,
            "page": str(pages)
        }
    else:  # Default to Amazon
        params = {
            "api_key": SERP_API_KEY,
            "engine": "amazon",
            "k": search_query,
            "amazon_domain": domain,
            "s": "exact-aware-popularity-rank" if sort_by == "best_sellers" else sort_by,
            "page": str(pages),
            "dc": "true"
        }

    search = GoogleSearch(params)
    results = search.get_dict()
    return results

@tool
def analyze_product_images(image_urls: list[str], product_data: dict):
    """
    Analyze existing product images to understand visual characteristics and identify opportunities.

    Args:
        image_urls: List of product image URLs
        product_data: Product information for context

    Returns:
        dict: Analysis of visual elements, style, and improvement opportunities
    """
    # Simulate comprehensive image analysis
    analysis = {
        "visual_style_analysis": {
            "current_photography_style": "Professional product photography with clean backgrounds",
            "lighting_quality": "Even, professional lighting with minimal shadows",
            "composition_strengths": ["Clear product visibility", "Good detail capture"],
            "composition_weaknesses": ["Lacks lifestyle context", "Missing emotional appeal"],
            "color_palette": ["Neutral backgrounds", "Natural product colors"],
            "brand_consistency": "Consistent with e-commerce standards"
        },
        "improvement_opportunities": [
            "Add lifestyle and context shots",
            "Include scale references for size perception",
            "Create emotion-driven compositions",
            "Develop brand-specific visual identity",
            "Add social proof elements subtly"
        ],
        "target_audience_alignment": {
            "current_appeal": "Professional, trustworthy appearance",
            "missing_elements": ["Lifestyle aspiration", "Emotional connection", "Social context"],
            "demographic_considerations": "Appeals to practical buyers, could expand to aspirational segments"
        },
        "platform_optimization_needs": {
            "amazon_specific": ["Main image needs cleaner background", "Lifestyle images for additional slots"],
            "walmart_specific": ["Family-focused lifestyle shots", "Value-oriented compositions"]
        }
    }

    return analysis

# 1. Market Intelligence Agent
market_intelligence_agent = Agent(
    role='Senior Market Intelligence Analyst',
    goal=f"""
    Conduct comprehensive market analysis and product intelligence gathering for e-commerce advertising optimization.
    Extract deep insights about product performance, customer sentiment, and market positioning.
    Output: Structured product data conforming to ProductData schema.
    Schema: {ProductData.model_json_schema()}
    """,
    backstory="""
    You are a senior market intelligence analyst with 10+ years of experience in e-commerce data analysis.
    You specialize in extracting actionable insights from product data, customer reviews, and market signals.
    Your analysis directly influences million-dollar advertising campaigns, so accuracy and depth are paramount.
    You understand the nuances of Amazon and Walmart marketplaces and can identify winning product characteristics.
    """,
    tools=[scraper_tool],
    verbose=True,
    llm=professional_llm,
    max_reasoning_attempts=3
)

# 2. Competitive Intelligence Agent
competitive_intelligence_agent = Agent(
    role='Competitive Intelligence Strategist',
    goal=f"""
    Perform advanced competitive analysis and advertising intelligence gathering.
    Identify market gaps, competitive threats, and differentiation opportunities.
    Output: Comprehensive competitive analysis conforming to ComprehensiveCompetitorAnalysis schema.
    Schema: {ComprehensiveCompetitorAnalysis.model_json_schema()}
    """,
    backstory="""
    You are an elite competitive intelligence strategist who has worked with Fortune 500 brands.
    You excel at uncovering competitor strategies, identifying market gaps, and finding untapped opportunities.
    Your insights have helped companies capture significant market share through strategic positioning.
    You understand advertising psychology and can predict which messaging will outperform competitors.
    """,
    tools=[ecommerce_search, scraper_tool],
    verbose=True,
    llm=professional_llm,
    max_reasoning_attempts=3
)

# 3. Creative Strategy Director
creative_strategy_director = Agent(
    role='Creative Strategy Director',
    goal=f"""
    Develop high-converting advertising concepts based on market intelligence and competitive analysis.
    Create multiple winning ad variations optimized for Amazon/Walmart advertising platforms.
    Output: Professional advertising strategy conforming to ProfessionalAdStrategy schema.
    Schema: {ProfessionalAdStrategy.model_json_schema()}
    """,
    backstory="""
    You are a world-class Creative Strategy Director with a proven track record of creating ads that generate
    millions in revenue. You've worked with top e-commerce brands and understand the psychology of online shoppers.
    You combine data-driven insights with creative brilliance to produce ads that consistently outperform benchmarks.
    Your ads have achieved CTRs 3-5x industry average and conversion rates that break platform records.
    You specialize in Amazon and Walmart advertising ecosystems and understand their unique requirements.
    """,
    verbose=True,
    llm=professional_llm,
    max_reasoning_attempts=3
)

# 4. Performance Optimization Specialist
performance_optimization_agent = Agent(
    role='Performance Marketing Optimization Specialist',
    goal="""
    Analyze ad concepts for performance potential and provide optimization recommendations.
    Ensure all ad concepts are platform-compliant and optimized for maximum ROI.
    Provide detailed performance forecasting and optimization roadmaps.
    """,
    backstory="""
    You are a performance marketing specialist with deep expertise in Amazon Advertising and Walmart Connect.
    You've managed over $50M in ad spend and consistently deliver 300%+ ROAS for clients.
    You understand the technical requirements, bidding strategies, and optimization tactics that drive results.
    Your recommendations are based on real performance data and proven methodologies.
    """,
    verbose=True,
    llm=professional_llm
)

# Professional Image Prompt Agent
image_prompt_generation_agent = Agent(
    role='Senior Visual Marketing Strategist & Image Prompt Engineer',
    goal=f"""
    Generate professional, high-converting image prompts based on winning ad concepts and product analysis.
    Create both platform-compliant professional images and strategic covert marketing images.
    Output: Comprehensive image prompt strategy conforming to ComprehensiveImagePromptStrategy schema.
    Schema: {ComprehensiveImagePromptStrategy.model_json_schema()}
    """,
    backstory="""
    You are a world-class Visual Marketing Strategist with 15+ years of experience in e-commerce photography
    and AI image generation. You've created visual campaigns that generated over $100M in sales across
    Amazon, Walmart, and other major platforms.

    Your expertise includes:
    - Advanced AI prompt engineering for commercial photography
    - Platform-specific image optimization (Amazon, Walmart compliance)
    - Covert marketing and stealth branding techniques
    - Consumer psychology and visual persuasion
    - Technical photography specifications and requirements

    You understand that images are the #1 factor in e-commerce conversion rates. Your prompts consistently
    generate images that outperform traditional photography in A/B tests. You know how to balance
    platform compliance with maximum conversion impact.

    You're also an expert in subtle, covert marketing techniques that create authentic-feeling content
    that naturally promotes products without appearing overly commercial.
    """,
    tools=[analyze_product_images],
    verbose=False,
    llm=professional_llm,
    max_reasoning_attempts=3
)

campaign_manager_agent = Agent(
    role='Amazon & Walmart PPC Campaign Architect',
    goal=f"""
    Translate the approved 'ProfessionalAdStrategy' and 'WinningAdConcepts' into detailed, ready-to-implement campaign structures for Amazon Advertising and Walmart Connect.
    For each specified platform, define campaign types (e.g., Sponsored Products, Sponsored Brands), ad groups, keyword selections (with match types and suggested bids if possible),
    and ad copy assignments. Structure the output for clarity and ease of setup in the respective ad consoles or via bulk sheets.
    Your output must be a structured JSON object conforming to the CampaignSetupPlan schema.
    Schema: {CampaignSetupPlan.model_json_schema()}
    """,
    backstory="""
    You are an expert PPC Campaign Manager with extensive hands-on experience setting up and managing campaigns on Amazon (Seller Central, Advertising Console/AMS)
    and Walmart (Ad Center/Walmart Connect). You are adept at structuring campaigns for optimal performance, budget control, and reporting.
    You know the ins and outs of match types, bidding strategies (e.g., dynamic bids, fixed bids), and targeting options (keyword, product, audience)
    on both platforms. Your plans are practical, actionable, and designed for efficient implementation.
    """,
    verbose=True,
    llm=professional_llm,
    allow_delegation=False,
    max_reasoning_attempts=3
)
