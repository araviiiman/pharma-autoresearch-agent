import prepare

# ---------------------------------------------------------------------------
# The Agent's function - edit this to improve detection!
# ---------------------------------------------------------------------------

def is_adverse_event(text):
    """
    Returns 1 if the text describes a side effect or adverse reaction, else 0.
    """
    keywords = ['side effect', 'side-effect', 'adverse', 'reaction', 'allergic', 'rash', 'nausea']
    text_lower = text.lower()
    for keyword in keywords:
        if keyword in text_lower:
            return 1
            
    # Very conservative additions for rating <= 4
    if 'nauseous' in text_lower or 'headache' in text_lower:
        if 'worst' in text_lower or 'not recommend' in text_lower or 'horrible' in text_lower:
            return 1
                
    return 0

# ---------------------------------------------------------------------------
# Execution loop for evaluation
# ---------------------------------------------------------------------------

def run_evaluation():
    # Load dataset
    data = prepare.load_datasets()
    
    y_true = []
    y_pred = []
    
    for item in data:
        review = item['review']
        label = item['has_side_effect']
        
        prediction = is_adverse_event(review)
        
        y_true.append(label)
        y_pred.append(prediction)
    
    # Calculate F1-score
    f1 = prepare.calculate_metrics(y_true, y_pred)
    
    # Final score is 1 - F1 (lower is better as per autoresearch architecture)
    final_score = 1.0 - f1
    print(f"final score: {final_score:.4f}")

if __name__ == "__main__":
    run_evaluation()
