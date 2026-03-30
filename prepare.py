import pandas as pd
from sklearn.metrics import f1_score

def load_datasets():
    """
    Loads pharma_test.csv and ensures it has 'review' and 'has_side_effect' columns.
    If 'has_side_effect' is missing, it generates labels based on a heuristic.
    """
    df = pd.read_csv('data/processed/pharma_test.csv')
    
    # Ensure has_side_effect exists for evaluation
    if 'has_side_effect' not in df.columns:
        # Ground truth heuristic: low rating OR mention of side effects/adverse reactions
        keywords = ['side effect', 'side-effect', 'adverse', 'reaction', 'allergic', 'rash', 'nausea']
        df['has_side_effect'] = ((df['rating'] <= 4) | 
                                 (df['review'].str.contains('|'.join(keywords), case=False, na=False))).astype(int)
    
    # Return as list of dicts for the agent to use
    return df[['review', 'has_side_effect']].to_dict('records')

def calculate_metrics(y_true, y_pred):
    """
    Calculates F1-score.
    """
    f1 = f1_score(y_true, y_pred)
    return f1
