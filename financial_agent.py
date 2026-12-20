"""
Financial AI Agent
Combines web search with Yahoo Finance data to summarize market news
and company/stock information.

Required environment variables:
    GROQ_API_KEY
    PHI_API_KEY
"""

import os
from dotenv import load_dotenv
from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.duckduckgo import DuckDuckGo
from phi.tools.yfinance import YFinanceTools


def build_agents():
    """Create the web-search, finance, and combined assistant agents."""
    load_dotenv()

    required_keys = ("GROQ_API_KEY", "PHI_API_KEY")
    missing = [key for key in required_keys if not os.getenv(key)]
    if missing:
        raise EnvironmentError(
            "Missing environment variable(s): "
            + ", ".join(missing)
            + ". Add them to your .env file; see .env.example."
        )

    model = Groq(id="llama-3.3-70b-versatile")

    web_search_agent = Agent(
        name="Web Search Agent",
        role="Search the web for current financial news and information",
        model=model,
        tools=[DuckDuckGo()],
        instructions=["Always include sources in your response."],
        show_tool_calls=True,
        markdown=True,
    )

    finance_agent = Agent(
        name="Finance AI Agent",
        role="Analyze stocks and provide company and market information",
        model=model,
        tools=[
            YFinanceTools(
                stock_price=True,
                analyst_recommendations=True,
                company_info=True,
                company_news=True,
            )
        ],
        instructions=["Use tables to display financial data where useful."],
        show_tool_calls=True,
        markdown=True,
    )

    multi_agent = Agent(
        name="Financial Assistant",
        team=[web_search_agent, finance_agent],
        model=model,
        instructions=[
            "Combine web information with financial data.",
            "Provide comprehensive, clearly structured analysis.",
            "Distinguish reported facts from interpretation.",
            "Always include sources when available.",
            "Do not present information as guaranteed investment advice.",
        ],
        show_tool_calls=True,
        markdown=True,
    )
    return multi_agent


if __name__ == "__main__":
    assistant = build_agents()
    assistant.print_response(
        "Summarize analyst recommendations and latest news for Infosys.",
        markdown=True,
    )
