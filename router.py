'''from semantic_router import Route, SemanticRouter
from semantic_router.encoders import HuggingFaceEncoder

# Encoder
encoder = HuggingFaceEncoder(
    name="sentence-transformers/all-MiniLM-L6-v2"
)

# FAQ Route (policies, general questions)
faq = Route(
    name='faq',
    utterances=[
        'what is the return policy',
        'return policy details',
        'refund policy',
        'what is your refund policy',
        'refund process',
        'how refunds work',
        'international shipping',
        'do you ship internationally',
        'payment methods',
        'available payment options',
        'discount offers',
        'promo code usage',
        'cancel order',
        'can i cancel my order',
        'order cancellation policy',
        'modify my order',
        'change my order'
    ]
)

# Product / SQL Route
sql = Route(
    name='sql',
    utterances=[
        "buy nike shoes",
        "shoes under 3000",
        "formal shoes size 9",
        "puma shoes on sale",
        "price of running shoes",
        "cheap sneakers",
        "best shoes deals"
    ]
)

# Order Route (IMPORTANT separation)
order = Route(
    name='order',
    utterances=[
        'track my order',
        'order status',
        'where is my order',
        'how can i track my order',
        'track shipment'
    ]
)

# Router
router = SemanticRouter(
    encoder=encoder,
    routes=[faq, sql, order],
    auto_sync='local'
)

# Safe Router (NO MORE None)
def safe_router(query):
    result = router(query)

    print("DEBUG:", result)

    if result is None:
        return Route(name="fallback", utterances=[])

    # Confidence check
    if hasattr(result, "score") and result.score < 0.3:
        print("Low confidence:", result.score)
        return Route(name='faq', utterances=[])

    return result '''

# =========================================================
# LLM BASED INTENT CLASSIFICATION USING GROQ
# =========================================================

# Install:
# pip install groq

from groq import Groq

# ---------------------------------------------------------
# GROQ API KEY
# ---------------------------------------------------------
client = Groq(
    api_key=('Groq_Api_key')
)

# ---------------------------------------------------------
# FEW SHOT LEARNING EXAMPLES
# ---------------------------------------------------------
FEW_SHOT_EXAMPLES = """
User: what is your refund policy
Intent: FAQ

User: can i cancel my order
Intent: FAQ

User: how refunds work
Intent: FAQ

User: payment methods available
Intent: FAQ

User: do you ship internationally
Intent: FAQ

User: shoes under 3000
Intent: SQL

User: nike running shoes
Intent: SQL

User: puma shoes on sale
Intent: SQL

User: formal shoes size 9
Intent: SQL

User: cheap sneakers
Intent: SQL

"""

# ---------------------------------------------------------
# CLASSIFICATION FUNCTION
# ---------------------------------------------------------

def classify_intent(query):

    prompt = f"""
    You are an intelligent e-commerce intent classifier.
    
    Your task:
    Classify the user query into ONLY one intent.
    
    Possible intents:
    1. FAQ
    2. SQL
    4. FALLBACK
    
    Rules:
    - FAQ = policies, refunds, payments, cancellation, or other based on query relevant
    - SQL = product search, pricing, shopping queries, or other based on query relevant
    - FALLBACK = unrelated queries
    
    Examples:
    {FEW_SHOT_EXAMPLES}
    
    Now classify this query.
    
    User: {query}
    return direct intent word not any other
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0,
        max_tokens=200
    )

    intent = response.choices[0].message.content.strip()

    return intent


# ---------------------------------------------------------
# # TESTING
# # ---------------------------------------------------------
#
queries = [
    "refund policy",
    "track my order",
    "nike shoes under 4000",
    "how are you",
    "cancel my order",
    "cheap running shoes",
    "where is my package"
]

for q in queries:
    result = classify_intent(q)

    print("\n----------------------")
    print("Query :", q)
    print("Intent:", result.lower())