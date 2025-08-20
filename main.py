from src.marketing_crew import run_professional_ads_automation, load_and_format_json
import argparse
import sys

def main():
    """
    Main function to run the professional ads automation script.
    """
    parser = argparse.ArgumentParser(description="Professional Ads Automation System")
    parser.add_argument("--product-url", type=str, help="The URL of the product to analyze.")
    parser.add_argument("--target-platforms", nargs="+", default=["amazon.com"], help="Target e-commerce platforms.")
    parser.add_argument("--competitor-count", type=int, default=1, help="Number of competitors to analyze.")
    parser.add_argument("--ad-concept-count", type=int, default=1, help="Number of ad concepts to generate.")
    
    args = parser.parse_args()

    if not args.product_url:
        # Example execution if no URL is provided
        print("No product URL provided. Running with an example URL.")
        args.product_url = "https://www.amazon.com/MSI-Codex-Gaming-Desktop-A8NVP-436US/dp/B0F15TM77B"

    run_professional_ads_automation(
        product_url=args.product_url,
        target_platforms=args.target_platforms,
        competitor_count=args.competitor_count,
        ad_concept_count=args.ad_concept_count,
    )

    # Load and format the generated JSON files
    output_files = [
        "ai-ads-output/market_intelligence.json",
        "ai-ads-output/creative_strategy.json",
        "ai-ads-output/competitive_analysis.json",
        "ai-ads-output/campaign_setup_plan.json",
        "ai-ads-output/image_prompt_strategy.json",
    ]
    for file_path in output_files:
        load_and_format_json(file_path)

if __name__ == "__main__":
    main()