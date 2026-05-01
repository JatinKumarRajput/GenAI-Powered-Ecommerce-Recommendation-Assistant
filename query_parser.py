import re

def parse_query(query: str):
    q = query.lower()

    # price
    max_price = None
    match = re.search(r'under\s*₹?(\d+)', q)
    if match:
        max_price = int(match.group(1))

    # category
    category = None
    if "shoe" in q:
        category = "shoes"
    elif "cloth" in q or "jacket" in q or "hoodie" in q:
        category = "clothing"
    elif "electronic" in q or "headphone" in q:
        category = "electronics"

    # keywords
    keywords = []
    for word in ["black", "white", "running", "winter", "casual"]:
        if word in q:
            keywords.append(word)

    return {
        "max_price": max_price,
        "category": category,
        "keywords": keywords
    }