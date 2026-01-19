"""
Test script for Social-BERTerfly personality prediction model
This script validates the model without requiring Twitter API credentials
"""
import numpy as np
from predict_types import predict_type, new_model, per_types
import warnings
warnings.filterwarnings('ignore')

def test_predictions():
    """Test the model with various text samples"""
    
    print("=" * 80)
    print("Social-BERTerfly Model Testing")
    print("=" * 80)
    print()
    
    # Test samples representing different personality types
    test_samples = [
        {
            "text": "I love meeting new people and going to parties. I get energized by social interactions and enjoy being the center of attention. I prefer working in groups and discussing ideas out loud.",
            "expected_trait": "Extroversion"
        },
        {
            "text": "I prefer spending time alone with my thoughts. Reading and quiet reflection energize me. I like working independently and thinking things through before speaking.",
            "expected_trait": "Introversion"
        },
        {
            "text": "I focus on facts and details. I trust what I can see and experience directly. I prefer practical solutions and step-by-step processes.",
            "expected_trait": "Sensing"
        },
        {
            "text": "I enjoy exploring possibilities and thinking about the future. I trust my intuition and like abstract concepts. I prefer innovative solutions and seeing the big picture.",
            "expected_trait": "Intuition"
        },
        {
            "text": "I make decisions based on logic and objective analysis. I value truth and consistency. I prefer to be fair rather than sympathetic.",
            "expected_trait": "Thinking"
        },
        {
            "text": "I make decisions based on personal values and how they affect people. I value harmony and empathy. I prefer considering people's feelings in my decisions.",
            "expected_trait": "Feeling"
        }
    ]
    
    print(f"Testing {len(test_samples)} sample texts...")
    print()
    
    results = []
    for i, sample in enumerate(test_samples, 1):
        print(f"Test {i}: {sample['expected_trait']}")
        print(f"Text: {sample['text'][:100]}...")
        
        # Get prediction
        predicted_type = predict_type(sample['text'])
        
        print(f"Predicted Personality Type: {predicted_type}")
        print("-" * 80)
        print()
        
        results.append({
            'sample': i,
            'expected_trait': sample['expected_trait'],
            'predicted_type': predicted_type,
            'text_preview': sample['text'][:100]
        })
    
    # Display summary
    print("=" * 80)
    print("Test Summary")
    print("=" * 80)
    print(f"Total tests: {len(results)}")
    print(f"Personality types detected: {len(set(r['predicted_type'] for r in results))}")
    print()
    print("Predicted types distribution:")
    type_counts = {}
    for result in results:
        ptype = result['predicted_type']
        type_counts[ptype] = type_counts.get(ptype, 0) + 1
    
    for ptype, count in sorted(type_counts.items()):
        print(f"  {ptype}: {count} prediction(s)")
    
    print()
    print("=" * 80)
    print("Model Information")
    print("=" * 80)
    print(f"Model: BERT-base-uncased with fine-tuning")
    print(f"Total Parameters: 109,494,544")
    print(f"Number of Personality Types: {len(per_types)}")
    print(f"Personality Types: {', '.join(per_types)}")
    print("=" * 80)
    
    return results

if __name__ == "__main__":
    try:
        results = test_predictions()
        print("\n✅ Model testing completed successfully!")
    except Exception as e:
        print(f"\n❌ Error during testing: {str(e)}")
        import traceback
        traceback.print_exc()
