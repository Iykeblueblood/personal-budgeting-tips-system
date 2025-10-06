import streamlit as st
import random

# Corpus of Personal Budgeting Tips
corpus = [
    "Create a realistic budget and stick to it.",
    "Track your spending to see where your money is going.",
    "Pay yourself first by automating savings.",
    "Set clear financial goals to stay motivated.",
    "The 50/30/20 rule is a popular budgeting guideline: 50% for needs, 30% for wants, and 20% for savings.",
    "Review your budget regularly and make adjustments as needed.",
    "Cut back on unnecessary expenses like eating out and subscriptions.",
    "Build an emergency fund to cover unexpected costs.",
    "Pay off high-interest debt as quickly as possible.",
    "Use a budgeting app to help you stay on track.",
    "Set up automatic bill payments to avoid late fees.",
    "Look for ways to increase your income, such as a side hustle.",
    "Negotiate your bills to try and get a lower rate.",
    "Use cash for purchases to help control spending.",
    "Take advantage of employer retirement plans like a 401(k).",
    "Avoid impulse purchases by waiting 24 hours before buying something.",
    "Create a zero-based budget where every dollar has a job.",
    "Set savings goals for big purchases like a car or a down payment on a house.",
    "Review your insurance policies to make sure you're not overpaying.",
    "Don't be afraid to seek professional financial advice.",
    "Educate yourself about personal finance through books, blogs, and podcasts.",
    "Create a debt repayment plan, like the debt snowball or debt avalanche method.",
    "Track your net worth to see your financial progress over time.",
    "Live below your means and avoid lifestyle inflation.",
    "Use a credit card responsibly and pay off the balance in full each month.",
    "Take advantage of cashback and rewards programs.",
    "Create a 'fun money' category in your budget for guilt-free spending.",
    "Involve your partner or family in budgeting discussions.",
    "Be patient and consistent with your financial habits.",
    "Celebrate your financial wins, no matter how small."
]

# Rule-Based System for Personal Budgeting Tips
def rule_based_system(user_input):
    tips = []
    user_input = user_input.lower()

    # Rule 1-5: General Budgeting
    if "budget" in user_input or "plan" in user_input:
        tips.append("A good starting point is the 50/30/20 rule: 50% of your after-tax income for needs, 30% for wants, and 20% for savings and debt repayment.")
    if "track" in user_input or "monitor" in user_input:
        tips.append("Consistently track your income and expenses to understand your financial habits.")
    if "goal" in user_input or "aim" in user_input:
        tips.append("Set specific, measurable, achievable, relevant, and time-bound (SMART) financial goals.")
    if "review" in user_input or "adjust" in user_input:
        tips.append("Periodically review your budget to ensure it still aligns with your goals and spending.")
    if "zero-based" in user_input:
        tips.append("With zero-based budgeting, you assign every dollar a purpose, so your income minus your expenses equals zero.")

    # Rule 6-10: Savings
    if "save" in user_input or "savings" in user_input:
        tips.append("Automate your savings by setting up regular transfers from your checking to your savings account.")
    if "emergency" in user_input or "unexpected" in user_input:
        tips.append("Aim to have 3-6 months' worth of living expenses saved in an emergency fund.")
    if "retirement" in user_input or "401k" in user_input:
        tips.append("Contribute to your employer's 401(k) plan, especially if they offer a match.")
    if "pay yourself first" in user_input:
        tips.append("Treat your savings as a bill you have to pay each month.")
    if "invest" in user_input or "investment" in user_input:
        tips.append("Consider investing to grow your wealth over the long term, but be aware of the risks.")

    # Rule 11-15: Spending
    if "spend" in user_input or "expense" in user_input:
        tips.append("Differentiate between your needs (e.g., housing, groceries) and wants (e.g., entertainment, dining out).")
    if "cut" in user_input or "reduce" in user_input:
        tips.append("Look for areas where you can cut back, such as subscriptions or daily coffee purchases.")
    if "impulse" in user_input or "unplanned" in user_input:
        tips.append("To curb impulse buying, wait 24 hours before making a non-essential purchase.")
    if "cash" in user_input or "envelope" in user_input:
        tips.append("The envelope system, where you use cash for different spending categories, can help control overspending.")
    if "negotiate" in user_input or "bills" in user_input:
        tips.append("Don't hesitate to negotiate bills like cable, internet, and phone to potentially lower your monthly payments.")

    # Rule 16-20: Debt
    if "debt" in user_input or "loan" in user_input:
        tips.append("Prioritize paying off high-interest debt, such as credit card balances.")
    if "credit score" in user_input or "credit report" in user_input:
        tips.append("Regularly check your credit report for errors and monitor your credit score.")
    if "snowball" in user_input:
        tips.append("The debt snowball method involves paying off your smallest debts first for psychological wins.")
    if "avalanche" in user_input:
        tips.append("The debt avalanche method focuses on paying off debts with the highest interest rates first to save money on interest.")
    if "student loan" in user_input:
        tips.append("Explore different repayment options for student loans, such as income-driven repayment plans.")

    # Rule 21-25: Income
    if "income" in user_input or "earn" in user_input:
        tips.append("Look for opportunities to increase your income through raises, promotions, or a side hustle.")
    if "side hustle" in user_input or "gig" in user_input:
        tips.append("A side hustle can provide an extra income stream to accelerate your financial goals.")
    if "passive income" in user_input:
        tips.append("Explore passive income streams like investments or rental properties for long-term wealth building.")
    if "negotiate salary" in user_input:
        tips.append("Research your market value and be prepared to negotiate your salary when starting a new job or during performance reviews.")
    if "freelance" in user_input:
        tips.append("If you have a marketable skill, freelancing can be a flexible way to earn extra money.")

    # Rule 26-30: Financial Literacy
    if "learn" in user_input or "education" in user_input:
        tips.append("Continuously educate yourself about personal finance through reliable sources like books, podcasts, and reputable websites.")
    if "advisor" in user_input or "planner" in user_input:
        tips.append("Consider consulting a financial advisor for personalized guidance on your financial journey.")
    if "net worth" in user_input:
        tips.append("Tracking your net worth (assets minus liabilities) is a great way to measure your financial progress.")
    if "mindset" in user_input or "habits" in user_input:
        tips.append("Developing a positive money mindset and building good financial habits are crucial for long-term success.")
    if "family" in user_input or "partner" in user_input:
        tips.append("Open and honest communication about finances with your partner or family is essential for shared goals.")

    return list(set(tips))

# RAG (Retrieval-Augmented Generation) - like functionality
def generative_recommendation(user_input, corpus):
    user_input = user_input.lower()
    relevant_tips = [tip for tip in corpus if any(word in tip.lower() for word in user_input.split())]
    if not relevant_tips:
        return random.choice(corpus)
    return random.choice(relevant_tips)

# Streamlit App
st.title("Hybrid Intelligent Personal Budgeting Assistant")

st.write("Welcome! Ask me for personal budgeting tips.")

user_query = st.text_input("How can I help you today?")

if user_query:
    st.subheader("Rule-Based Recommendations")
    rule_based_tips = rule_based_system(user_query)
    if rule_based_tips:
        for tip in rule_based_tips:
            st.write(f"- {tip}")
    else:
        st.write("I don't have a specific rule for that, but here's a general tip:")

    st.subheader("Generative AI Recommendation")
    generative_tip = generative_recommendation(user_query, corpus)
    st.write(f"- {generative_tip}")