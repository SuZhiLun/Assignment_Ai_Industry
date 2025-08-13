"""Demo script to showcase the LangChain application features."""

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from mock_tools import FakeWeatherSearchTool, FakeCalculatorTool, FakeNewsSearchTool
from router import ConversationRouter

def run_mock_demo():
    print("🧪 Running mock demo with fake tools...")

    class MockLLM:
        def __ror__(self, other): return self
        def __or__(self, other): return self
        def invoke(self, inputs):
            q = inputs.get("query", "").lower()
            if "weather" in q: return "weather_search"
            elif "calculate" in q or "*" in q or "+" in q: return "calculator"
            elif "news" in q: return "news_search"
            else: return "general_chat"

    tools = [FakeWeatherSearchTool(), FakeCalculatorTool(), FakeNewsSearchTool()]
    router = ConversationRouter(MockLLM(), tools)

    demo_queries = [
        "What's the weather like in Paris now?",
        "Calculate 15 * 23",
        "Find me news about artificial intelligence",
        "Hello! How are you doing today?"
    ]

    for query_text, tool, param in demo_queries:
        print(f"\n💬 You: {query_text}")
        try:
            response = tool._run(param)
            print(f"🤖 Assistant: {response}")
        except Exception as e:
            print(f"🤖 Assistant: Error: {str(e)}")

def run_demo():
    """Run a demonstration of the application features."""
    print("🚀 LangChain Application Demo")
    print("=" * 40)

    load_dotenv()

    demo_queries = [
        "What's the weather like in Paris now?",
        "Calculate 15 * 23",
        "Find me news about artificial intelligence",
        "Hello! How are you doing today?"
    ]

    # Check if API key is available
    if not os.getenv("GOOGLE_API_KEY"):
        print("⚠️  No Google API key found. Using mock responses for demo.")
        run_mock_demo()
        return

    # Initialize LLM
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.7,
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )

    # Initialize tools (using the mock tools here for demo)
    tools = [FakeWeatherSearchTool(), FakeCalculatorTool(), FakeNewsSearchTool()]

    # Initialize router
    router = ConversationRouter(llm, tools,)
    
    print("\n🎯 Running demo queries...")
    
    for query in demo_queries:
        print(f"\n💬 You: {query}")
        try:
            response = router.process_message(query)
            print(f"🤖 Assistant: {response}")
        except Exception as e:
            print(f"🤖 Assistant: Error: {str(e)}")

if __name__ == "__main__":
    run_demo()