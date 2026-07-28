import os
from openai import OpenAI

# Initialize the OpenAI client configured for Groq's free API
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ.get("AI_API_KEY")
)

def get_code_diff():
    # Reads the code changes passed from the GitHub Actions environment
    diff = os.environ.get("CODE_DIFF", "No changes provided.")
    return diff

def review_code(diff):
    prompt = f"""
    You are an expert senior software engineer and security auditor. 
    Review the following code changes (git diff). Look for bugs, security vulnerabilities (like hardcoded credentials or SQL injection), and code style improvements.
    Keep your feedback concise, actionable, and structured using markdown bullet points.

    Code Changes:
    {diff}
    """
    
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # Fast and powerful open-source model via Groq
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error communicating with AI API: {str(e)}"

if __name__ == "__main__":
    print("--- Starting AI Code Review ---")
    diff_data = get_code_diff()
    
    if diff_data and diff_data != "No changes provided.":
        review_result = review_code(diff_data)
        print("\n=== AI REVIEW REPORT ===")
        print(review_result)
    else:
        print("No code diff found to review.")