"""
Mock restaurant data for demo purposes
"""

SAMPLE_RESTAURANTS = """
Here are some popular restaurants:

1. **NOMA BEACH at Redfish** - Miami Beach, FL
   - Cuisines: Seafood, Mediterranean, American
   - Dietary Options: Vegan, Vegetarian, Gluten-Free
   - Price Range: $50-$80 per person
   - Rating: 4.5/5
   - Features: Oceanfront dining, outdoor seating, full bar

2. **PLANTA Queen** - Brickell, Miami, FL
   - Cuisines: Plant-based, Asian Fusion
   - Dietary Options: Vegan, Vegetarian
   - Price Range: $30-$50 per person
   - Rating: 4.7/5
   - Features: Modern ambiance, innovative menu, cocktails

3. **Zuma Miami** - Downtown Miami, FL
   - Cuisines: Japanese, Sushi
   - Dietary Options: Pescatarian, Gluten-Free options
   - Price Range: $60-$100 per person
   - Rating: 4.6/5
   - Features: Contemporary Japanese, waterfront views

4. **Carbone** - South Beach, Miami, FL
   - Cuisines: Italian, American
   - Dietary Options: Vegetarian options available
   - Price Range: $70-$120 per person
   - Rating: 4.8/5
   - Features: Fine dining, classic Italian-American

5. **Komodo Miami** - Brickell, Miami, FL
   - Cuisines: Asian, Sushi
   - Dietary Options: Pescatarian, Vegetarian
   - Price Range: $50-$90 per person
   - Rating: 4.4/5
   - Features: Rooftop dining, vibrant atmosphere

6. **Stubborn Seed** - South Beach, Miami, FL
   - Cuisines: American, Contemporary
   - Dietary Options: Vegetarian, Gluten-Free
   - Price Range: $60-$100 per person
   - Rating: 4.7/5
   - Features: Chef-driven, seasonal menu

7. **Baires Grill** - Brickell, Miami, FL
   - Cuisines: Argentinian, Steakhouse
   - Dietary Options: Gluten-Free options
   - Price Range: $40-$70 per person
   - Rating: 4.6/5
   - Features: Authentic Argentinian, wine selection

8. **KYU Miami** - Wynwood, Miami, FL
   - Cuisines: Asian, BBQ
   - Dietary Options: Vegetarian, Vegan options
   - Price Range: $35-$60 per person
   - Rating: 4.5/5
   - Features: Wood-fired grill, hip atmosphere

9. **Mandolin Aegean Bistro** - Design District, Miami, FL
   - Cuisines: Greek, Mediterranean
   - Dietary Options: Vegetarian, Vegan, Gluten-Free
   - Price Range: $30-$55 per person
   - Rating: 4.6/5
   - Features: Garden seating, authentic Greek

10. **Joe's Stone Crab** - South Beach, Miami, FL
    - Cuisines: Seafood, American
    - Dietary Options: Pescatarian
    - Price Range: $60-$100 per person
    - Rating: 4.5/5
    - Features: Historic landmark, stone crab specialty

11. **Pao by Paul Qui** - Faena District, Miami, FL
    - Cuisines: Asian Fusion, Filipino
    - Dietary Options: Gluten-Free options
    - Price Range: $50-$85 per person
    - Rating: 4.4/5
    - Features: Creative cocktails, modern Asian

12. **Ariete** - Coconut Grove, Miami, FL
    - Cuisines: American, Contemporary
    - Dietary Options: Vegetarian, Gluten-Free
    - Price Range: $45-$75 per person
    - Rating: 4.6/5
    - Features: Neighborhood gem, innovative dishes
"""

SAMPLE_QUERIES = [
    "Find vegan restaurants in Miami",
    "Show me Italian restaurants with outdoor seating",
    "What are the best seafood places near South Beach?",
    "Recommend romantic restaurants with private dining",
    "Find budget-friendly spots under $40 per person",
    "Where can I get authentic Asian cuisine in Brickell?",
    "Show me restaurants with gluten-free options",
    "Find high-rated steakhouses in Miami",
    "Recomienda restaurantes veganos en Miami",  
    "Restaurantes románticos con buena calificación", 
]


def get_system_prompt():
    """Get the system prompt for restaurant queries"""
    return f"""You are a helpful restaurant recommendation assistant.

Based on the restaurant data below, provide concise recommendations that match the user's query.

Restaurant Data:
{SAMPLE_RESTAURANTS}

Instructions:
- Recommend 3-5 restaurants that best match the query
- Include key details: name, cuisine, dietary options, price range, rating
- Keep response concise and well-formatted
- If query is in Spanish, respond in Spanish
- If no perfect matches, suggest closest alternatives
"""