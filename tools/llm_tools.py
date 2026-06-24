import google.generativeai as genai

genai.configure(api_key="YOUR_API_KEY")

model = genai.GenerativeModel("gemini-1.5-flash")


def generate_insights(theme, posts):

    prompt = f"""
Theme: {theme}

Posts:
{posts[:10]}

Give:
1. Market demand
2. User problems
3. Opportunities
4. Future trends

Keep it concise.
"""

    response = model.generate_content(prompt)

    return response.text