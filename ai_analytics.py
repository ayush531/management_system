from analytics import (
    basic_stats,
    department_analysis,
    year_trend,
    top_departments
)

def ai_analyst(query):
    q = query.lower()

    if "statistics" in q or "summary" in q:
        basic_stats()

    elif "department" in q:
        department_analysis()

    elif "year" in q or "trend" in q:
        year_trend()

    elif "top" in q:
        top_departments()

    else:
        print("❌ AI: Query samajh nahi aayi. Thoda clear bolo.")
