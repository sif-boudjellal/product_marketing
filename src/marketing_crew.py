
"""
Professional Amazon/Walmart Ads Automation System
AI-powered end-to-end ad generation and optimization platform
"""

import os
import json
from typing import List, Dict, Optional, Any

from crewai import  Crew, Process, LLM

from .config import SERP_API_KEY, SGAI_API_KEY,LLM_MODEL,output_dir


# LLM Configuration
professional_llm = LLM(
    model=LLM_MODEL,
    temperature=0.3
)


def load_and_format_json(file_path: str) -> Optional[Dict]:
    """Loads a JSON file and formats it for better readability."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, sort_keys=False, ensure_ascii=False)
        
        return data
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"Error processing file {file_path}: {e}")
        return None


from .agents import (
    market_intelligence_agent,
    competitive_intelligence_agent,
    creative_strategy_director,
    performance_optimization_agent,
    image_prompt_generation_agent,
    campaign_manager_agent,
)
from .tasks import (
    market_intelligence_task,
    competitive_analysis_task,
    creative_strategy_task,
    optimization_review_task,
    image_prompt_generation_task,
    campaign_setup_task,
)


# Updated Crew with Image Prompt Agent
professional_ads_crew = Crew(
    agents=[
        market_intelligence_agent,
        competitive_intelligence_agent,
        creative_strategy_director,
        performance_optimization_agent,
        image_prompt_generation_agent,
        campaign_manager_agent
    ],
    tasks=[
        market_intelligence_task,
        competitive_analysis_task,
        creative_strategy_task,
        optimization_review_task,
        image_prompt_generation_task,
        campaign_setup_task
    ],
    process=Process.sequential,
    verbose=False,

    # memory=True,  # Enable memory for better context retention across tasks
    # llm=professional_llm
)

# EXECUTION CONFIGURATION
def run_professional_ads_automation(
    product_url: str,
    target_platforms: List[str] = ["amazon.com", "walmart.com"],
    competitor_count: int = 2,
    ad_concept_count: int = 2
):
    """
    Execute the professional ads automation workflow

    Args:
        product_url: Target product URL for analysis
        target_platforms: E-commerce platforms to analyze
        competitor_count: Number of competitors to analyze
        ad_concept_count: Number of winning ad concepts to generate

    Returns:
        Complete analysis and ad strategy results
    """

    inputs = {
        'product_url': product_url,
        'target_platforms': target_platforms,
        'competitor_count': competitor_count,
        'ad_concept_count': ad_concept_count
    }

    print("🚀 Starting Professional Ads Automation System...")
    print(f"📊 Analyzing product: {product_url}")
    print(f"🎯 Target platforms: {', '.join(target_platforms)}")
    print(f"🔍 Analyzing {competitor_count} competitors")
    print(f"✨ Generating {ad_concept_count} winning ad concepts")

    results = professional_ads_crew.kickoff(inputs=inputs)

    print("✅ Professional Ads Automation Complete!")
    print(f"📁 Results saved to: {output_dir}")

    return results
