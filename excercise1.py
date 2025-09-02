# LangChain Model Switching: Groq API Integration
# 📚 Student Instructions: Groq Model Switching Exercise

# WHAT YOU'RE BUILDING
# You're going to build a LangChain-Groq integration system that can:
# 🔐 Manage API keys securely
# 🔄 Switch between different Groq models 
# 💬 Send queries to AI models

# This simulates how you'd work with the real langchain-groq package in production! 🚀
# 🚀 GETTING STARTED
# Step 1: Understand the Exercise Structure
# exercise.py - Your main working file (this is where you code!)
# hints tab- Complete reference (only look after you're done!)
# Mock classes*- Simulate real LangChain behavior (already provided)

# Step 2: Find Your Tasks
# Look for functions that start with implement_ - these are your functions to complete:
# implement_set_api_key()
# implement_llama_4_model()
# implement_llama_3_3_model()
# implement_query_model()



# 💡 IMPORTANT CONCEPTS
# **Model Names** 🏷️
# • Must be exact: "llama-4-8b-instant" ✅ vs "llama-4" ❌
# • Source: Get real names from console.groq.com
# • Case sensitive: Capital letters matter!



# **Temperature Settings** 🌡️
# Low (0.0): Predictable, consistent responses
# Medium (0.3): Balance of consistency and creativity
# High (1.0): Very creative, unpredictable responses

# **LangChain Message Format** 💬
# Structure: List of tuples
# Format: [("human", "your question here")]
# Role types: "human",  "assistant", "system"
# Next steps: Apply these same patterns with real `langchain-groq` in production projects! 🚀

# 🌟 *Good luck! Remember: the goal is understanding, not just passing tests. Take time to understand why each piece works the way it does. 💡

"""
Groq Model Switching Exercise - LangChain Integration

Instructions:
1. This exercise simulates langchain-groq integration patterns
2. You'll implement functions to switch between Groq models
3. Complete the functions below to demonstrate proper model switching
4. Use valid model names from the Groq website (console.groq.com)

Learning Objectives:
- Learn LangChain-Groq integration patterns
- Practice switching between different LLM models with full model names
- Understand proper class instantiation and method calls
- Master function composition and data structures

Note: This uses mock objects to simulate the langchain-groq package behavior!
Model names should match exactly what's available on console.groq.com
"""

import os

# Mock ChatGroq class to simulate the real langchain-groq behavior
class ChatGroq:
    """Mock ChatGroq class for educational purposes."""
    
    def __init__(self, model, temperature=0, max_retries=2):
        self.model = model
        self.temperature = temperature
        self.max_retries = max_retries
        self.valid_models = [
            "llama-4-8b-instant", 
            "llama-3.3-70b-versatile",
            "llama-3.1-8b-instant"
        ]
        
        if model not in self.valid_models:
            raise ValueError(f"Invalid model: {model}")
    
    def invoke(self, messages):
        """Mock invoke method that returns a simulated response."""
        if not isinstance(messages, list) or len(messages) == 0:
            raise ValueError("Messages must be a non-empty list")
        
        # Simulate different responses based on model and temperature
        if self.model == "llama-4-8b-instant":
            content = f"[Llama 4 Response] Machine learning is a subset of AI that enables computers to learn patterns from data without explicit programming."
        elif self.model == "llama-3.3-70b-versatile":
            if self.temperature > 0.2:
                content = f"[Llama 3.3 Creative Response] Machine learning is like teaching a computer to recognize patterns in data, much like how humans learn from experience!"
            else:
                content = f"[Llama 3.3 Response] Machine learning allows computers to learn and improve from data without being explicitly programmed."
        else:
            content = f"[Mock Response] This is a simulated response from {self.model}"
        
        return MockAIMessage(content)

class MockAIMessage:
    """Mock AI message response."""
    def __init__(self, content):
        self.content = content


def implement_set_api_key(api_key):
    """
    Set the GROQ_API_KEY environment variable.
    """
    os.environ["GROQ_API_KEY"] = api_key


def check_api_key():
    """
    Check if GROQ_API_KEY is set in environment variables.
    Raise an exception if the API key is not set.
    (This function is provided for you)
    """
    if "GROQ_API_KEY" not in os.environ:
        raise Exception("GROQ_API_KEY environment variable is required")


def implement_llama_4_model():
    """
    Create and return a ChatGroq instance for Llama 4.
    """
    return ChatGroq(
        model="llama-4-8b-instant",   # exact model name
        temperature=0                 # consistent responses
    )


def implement_llama_3_3_model():
    """
    Create and return a ChatGroq instance for Llama 3.3.
    """
    return ChatGroq(
        model="llama-3.3-70b-versatile",  # exact model name
        temperature=0.3                   # slightly creative
    )


def implement_query_model(model, prompt):
    """
    Send a query to the model and return the response content.
    """
    messages = [("human", prompt)]
    response = model.invoke(messages)
    return response.content


def implement_compare_models(prompt):
    """
    Query both models and return a dictionary with both responses.
    """
    llama4 = implement_llama_4_model()
    llama33 = implement_llama_3_3_model()

    return {
        "llama-4-8b-instant": implement_query_model(llama4, prompt),
        "llama-3.3-70b-versatile": implement_query_model(llama33, prompt)
    }


def main():
    """
    Main function to test your implementations.
    """
    print("🚀 Groq Model Switching Exercise (LangChain Integration)")
    print("=" * 55)
    print("📝 This exercise simulates langchain-groq package behavior!")
    print("🌐 Model names should match console.groq.com exactly")
    print()
    
    try:
        # Test your set_api_key implementation
        print("🔑 Setting API key...")
        implement_set_api_key("mock_api_key_for_testing")
        
        # Check if API key was set correctly
        check_api_key()
        print("✓ API key validation working!")
        
        # Test prompt
        test_prompt = "Explain the concept of machine learning in one sentence."
        
        # Test your model implementations
        print(f"\n🤖 Testing your Llama 4 implementation:")
        llama4 = implement_llama_4_model()
        response4 = implement_query_model(llama4, test_prompt)
        print(f"Llama 4: {response4}\n")
        
        print(f"🤖 Testing your Llama 3.3 implementation:")
        llama33 = implement_llama_3_3_model()
        response33 = implement_query_model(llama33, test_prompt)
        print(f"Llama 3.3: {response33}\n")
        
        # Test your comparison implementation
        print("🔄 Testing your model comparison:")
        comparison = implement_compare_models(test_prompt)
        print("Comparison results:")
        for model, response in comparison.items():
            print(f"  {model}: {response}")
        
        print("\n🎉 All implementations working!")
        print("✅ Great job implementing the LangChain-Groq patterns!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        if "GROQ_API_KEY" in str(e):
            print("\n💡 Check your implement_set_api_key() function!")
        else:
            print("📝 Check your function implementations!")
            print("🌐 Verify model names match console.groq.com exactly")


if __name__ == "__main__":
    main()
