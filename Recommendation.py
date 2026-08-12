# Define the catalog of items with their associated tags/categories
ITEM_CATALOG = {
    "The Matrix": ["sci-fi", "action", "technology"],
    "Inception": ["sci-fi", "thriller", "mind-bending"],
    "The Hangover": ["comedy", "fun", "friends"],
    "Interstellar": ["sci-fi", "space", "drama"],
    "Die Hard": ["action", "thriller", "classic"],
    "Superbad": ["comedy", "coming-of-age", "fun"],
    "Spirited Away": ["anime", "fantasy", "family"]
}

def get_recommendations(user_preferences, catalog):
    """
    Matches user preferences against item tags using intersection logic.
    Returns a sorted list of recommended items based on match count.
    """
    recommendations = {}
    
    # Convert user inputs to lowercase for case-insensitive matching
    user_prefs_set = {pref.strip().lower() for pref in user_preferences}
    
    for item, tags in catalog.items():
        # Convert tags to lowercase
        item_tags_set = {tag.lower() for tag in tags}
        
        # Find overlapping interests (intersection)
        matching_tags = user_prefs_set.intersection(item_tags_set)
        score = len(matching_tags)
        
        # Only recommend items with at least one match
        if score > 0:
            recommendations[item] = score
            
    # Sort items by highest match score first
    sorted_recommendations = sorted(recommendations.items(), key=lambda x: x[1], reverse=True)
    return sorted_recommendations

# --- Main Program Execution ---
if __name__ == "__main__":
    print("--- Welcome to the AI Recommendation System ---")
    print("Available categories: sci-fi, action, comedy, thriller, fun, space, anime, fantasy\n")
    
    # 1. Take User Input
    user_input = input("Enter your interests (separated by commas): ")
    preferences = user_input.split(",")
    
    # 2. Match Preferences Using Logic
    results = get_recommendations(preferences, ITEM_CATALOG)
    
    # 3. Display Recommended Items
    print("\n--- Your Recommendations ---")
    if results:
        for index, (item, score) in enumerate(results, 1):
            print(f"{index}. {item} (Match Score: {score})")
    else:
        print("No matches found for your current interests. Try adding more tags!")
