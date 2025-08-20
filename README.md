# AI-Powered Product Marketing Automation

This project is a sophisticated, AI-driven automation system designed to generate comprehensive marketing strategies for e-commerce products. By leveraging a crew of specialized AI agents, it performs deep market and competitor analysis to produce high-quality, actionable marketing collateral, from ad copy and campaign structures to creative image prompts.

The entire workflow is accessible through a user-friendly Streamlit interface, making it easy for anyone to generate a professional marketing plan for any product.

```mermaid
graph TD
    A(("🎯 START<br/>Product URL")) --> B["🔍 <b>Market Intelligence Agent</b><br/>Analyzes product data & images<br/>📊 Data Mining • 🖼️ Image Analysis"];
    
    subgraph Analysis["📈 ANALYSIS PHASE"]
        direction TB
        B --> B_Out["📋 Market Intelligence<br/>Report"]
        B --> C["🏆 <b>Competitive Intelligence Agent</b><br/>Finds 'best-seller' competitors<br/>🔎 Competitor Research • 📈 Trend Analysis"]
        C --> C_Out["⚡ Competitive<br/>Analysis"]
    end

    subgraph Strategy["💡 STRATEGY PHASE"]
        direction TB
        C --> D["🎨 <b>Creative Strategy Director</b><br/>Develops innovative ad concepts<br/>💭 Ideation • 🎪 Campaign Design"]
        D --> D_Out["✨ Creative Ad<br/>Concepts"]
        D --> E["⚡ <b>Performance Optimization Specialist</b><br/>Reviews for compliance & ROI<br/>📊 Analytics • ✅ Compliance Check"]
        E --> E_Out["🔧 Optimization<br/>Review"]
    end

    subgraph Execution["🚀 EXECUTION PHASE"]
        direction TB
        E --> F["🖼️ <b>Image Prompt Generation Agent</b><br/>Creates AI prompts for ad visuals<br/>🎨 Visual Strategy • 📝 Prompt Engineering"]
        F --> F_Out["🎯 Image Prompt<br/>Strategy"]
        F --> G["📋 <b>Campaign Manager Agent</b><br/>Builds ready-to-deploy campaigns<br/>⚙️ Setup Automation • 📅 Scheduling"]
        G --> G_Out["🎪 Campaign Setup<br/>Plan"]
    end

    G --> H(("🎉 SUCCESS<br/>Full Marketing<br/>Strategy"));

    %% Enhanced Styling
    classDef agent fill:#f0f9ff,stroke:#0ea5e9,stroke-width:3px,color:#0c4a6e,font-weight:bold;
    classDef output fill:#fef3c7,stroke:#f59e0b,stroke-width:2px,color:#92400e,font-weight:bold;
    classDef startEnd fill:#dcfce7,stroke:#16a34a,stroke-width:4px,color:#15803d,font-weight:bold;
    classDef phaseBox fill:#f8fafc,stroke:#64748b,stroke-width:2px,color:#334155;

    class A,H startEnd;
    class B,C,D,E,F,G agent;
    class B_Out,C_Out,D_Out,E_Out,F_Out,G_Out output;
    class Analysis,Strategy,Execution phaseBox;
```

---

## ✨ Features

- **Automated Market Intelligence**: Scrapes and analyzes product data, customer reviews, and market signals to build a deep understanding of the product's position.
- **In-depth Competitive Analysis**: Identifies and evaluates key competitors by searching for **"best_sellers"** in the product category, uncovering their advertising strategies, pricing, and market gaps.
- **Visual Strategy Analysis**: Analyzes the product's existing images to identify strengths, weaknesses, and opportunities for visual improvement.
- **AI-Driven Creative Strategy**: Generates multiple high-converting ad concepts, complete with headlines, descriptions, and calls-to-action.
- **Platform-Specific Campaign Planning**: Creates detailed, ready-to-implement campaign structures for Amazon and Walmart advertising platforms.
- **Advanced Image Prompt Generation**: Designs professional, high-converting image prompts based on winning ad concepts. These prompts can be used in AI image generators to create a new suite of winning ad images.
- **Interactive Web Interface**: A simple and intuitive UI built with Streamlit to configure and run the analysis, and to view the results in a clean, organized format.

---

## ⚙️ How It Works

The system is built on the **CrewAI** framework, which orchestrates a team of autonomous AI agents to perform complex tasks. Each agent has a specific role and expertise, and they collaborate sequentially to build the final marketing strategy.

### The Agents and Their Roles

1.  **Market Intelligence Agent**
    -   **Goal**: To build a foundational understanding of the product by gathering and analyzing all available data.
    -   **Role**: This agent acts as a data specialist. It scrapes the provided product URL to extract core information like title, price, category, and key features. Crucially, it also **analyzes the product's existing images** to assess their quality, style, and effectiveness, providing a baseline for the visual strategy.

2.  **Competitive Intelligence Agent**
    -   **Goal**: To identify and analyze the top competitors to uncover market dynamics and strategic opportunities.
    -   **Role**: This agent acts as a market researcher. It uses advanced search tools to find the **"best_sellers"** and top-performing products in the same category. It then analyzes their product pages, ad copy, and pricing to identify what makes them successful and where the market gaps lie.

3.  **Creative Strategy Director**
    -   **Goal**: To synthesize all the market and competitive data into actionable, high-converting ad concepts.
    -   **Role**: This agent is the creative brain of the operation. It takes the insights from the previous agents and develops multiple unique ad concepts. Each concept includes a hook, addresses a specific customer pain point, and provides optimized headlines, descriptions, and keywords for platforms like Amazon and Walmart.

4.  **Performance Optimization Specialist**
    -   **Goal**: To ensure the creative strategy is viable, compliant, and optimized for maximum return on investment (ROI).
    -   **Role**: This agent acts as a quality assurance expert. It reviews the ad concepts for platform compliance, assesses their performance potential, and provides a strategic roadmap for testing and optimization.

5.  **Image Prompt Generation Agent**
    -   **Goal**: To create a detailed visual strategy by generating professional, high-converting image prompts based on the winning ad concepts.
    -   **Role**: This agent is a visual marketing expert. It translates the ad concepts into detailed instructions for AI image generators. The output includes prompts for various image types (hero, lifestyle, detail shots) and even "covert" marketing images designed to look authentic and native. **You can use these prompts later to generate new, winning ad images** that are perfectly aligned with the campaign's strategic goals.

6.  **Campaign Manager Agent**
    -   **Goal**: To create a ready-to-deploy campaign structure for advertising platforms.
    -   **Role**: This agent is the PPC (Pay-Per-Click) specialist. It takes the ad concepts, keywords, and targeting information and organizes it into a structured plan, complete with campaigns and ad groups, that can be easily implemented in Amazon Advertising or Walmart Connect.

---

## 📂 Project Structure

```
.
├── .env_example
├── app.py                  # The Streamlit UI application
├── main.py                 # The command-line interface entry point
├── requirements.txt
└── src
    ├── __init__.py
    ├── agents.py           # Defines all CrewAI agents
    ├── config.py           # Manages API keys and environment variables
    ├── marketing_crew.py   # The core CrewAI crew and execution logic
    ├── schemas.py          # Defines all Pydantic data models (schemas)
    └── tasks.py            # Defines all CrewAI tasks
```

---

## 🚀 Getting Started

Follow these steps to set up and run the project locally.

### 1. Prerequisites

- Python 3.12+
- An environment management tool like `venv` or `conda`.

### 2. Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/sif-boudjellal/product_marketing.git
    cd product_marketing
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # For Windows
    python -m venv venv
    .\venv\Scripts\activate

    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up your API Keys:**
    -   Make a copy of the example `.env_example` file and name it `.env`.
    -   Open the `.env` file and add your API keys. You will need keys for:
        -   `GEMINI_API_KEY` (Google AI Studio)
        -   `SGAI_API_KEY` (ScrapeGraphAI)
        -   `SERP_API_KEY` (SerpApi.com)

---

## Usage

You can run the application using the Streamlit UI (recommended) or the command-line interface.

### Streamlit UI (Recommended)

This is the easiest way to interact with the project.

1.  **Run the app:**
    ```bash
    streamlit run app.py
    ```

2.  **Open your browser:** Navigate to the local URL provided by Streamlit (usually `http://localhost:8501`).

3.  **Use the interface:**
    -   Enter a product URL in the sidebar.
    -   Configure the analysis parameters (platforms, competitor count, etc.).
    -   Click "Start Analysis" and wait for the process to complete.
    -   View the results in the corresponding tabs.

### Command-Line Interface

For more advanced use cases or integration into other scripts.

1.  **Run the `main.py` script:**
    ```bash
    python main.py --product-url "YOUR_PRODUCT_URL"
    ```

2.  **Command-line arguments:**
    -   `--product-url`: (Required) The URL of the product to analyze.
    -   `--target-platforms`: The e-commerce platforms to target (e.g., `amazon.com` `walmart.com`). Default is `amazon.com`.
    -   `--competitor-count`: The number of competitors to analyze. Default is 5.
    -   `--ad-concept-count`: The number of ad concepts to generate. Default is 4.

---

## 📊 Outputs

The analysis generates several files in the `ai-ads-output/` directory:

-   `market_intelligence.json`: In-depth data about the product.
-   `competitive_analysis.json`: Insights into competitors' strategies.
-   `creative_strategy.json`: High-level ad concepts and messaging.
-   `campaign_setup_plan.json`: A detailed, structured plan for ad campaigns.
-   `image_prompt_strategy.json`: Ready-to-use prompts for AI image generators.
-   `optimization_review.md`: A final review with optimization recommendations.

---

## 🛠️ Technologies Used

-   **CrewAI**: For orchestrating autonomous AI agents.
-   **Streamlit**: For building the interactive web UI.
-   **Pydantic**: For robust data validation and schema definition.
-   **LLM**: Google Gemini
-   **Tools**: Serper, SerpApi, ScrapeGraphAI for web scraping and search.

---

## 📄 License

This project is licensed under the MIT License. See the `LICENSE` file for details.

---

Created by: **Sif Eddine Boudjellal**  
[LinkedIn](https://www.linkedin.com/in/sif-eddine-boudjellal/)
