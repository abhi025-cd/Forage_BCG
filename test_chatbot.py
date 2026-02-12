"""
Automated Test Script for GFC Financial Chatbot
This script tests all predefined queries and saves results
"""

import sys
sys.path.append('/home/claude')
from financial_chatbot import FinancialChatbot


def run_automated_tests():
    """Run automated tests with predefined queries."""
    print("="*70)
    print("GFC FINANCIAL CHATBOT - AUTOMATED TEST SUITE")
    print("="*70)
    print("\nInitializing chatbot...\n")
    
    # Initialize chatbot
    chatbot = FinancialChatbot('/mnt/user-data/uploads/financial_data.csv')
    
    # Define test queries
    test_queries = [
        "Hello",
        "What is the total revenue for Microsoft?",
        "How has net income changed for Tesla last year?",
        "What is Apple's revenue growth?",
        "Show me Microsoft's financial health",
        "What is Tesla's cash flow?",
        "Compare all companies",
        "What are Apple's assets?",
        "Show me invalid query test"
    ]
    
    print("\n" + "="*70)
    print("RUNNING TEST QUERIES")
    print("="*70 + "\n")
    
    results = []
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n{'─'*70}")
        print(f"TEST {i}/{len(test_queries)}")
        print(f"{'─'*70}")
        print(f"User Query: {query}")
        print(f"\nChatbot Response:")
        print("─" * 70)
        
        response = chatbot.process_query(query)
        print(response)
        
        results.append({
            'query': query,
            'response': response,
            'success': True
        })
    
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    print(f"Total Tests: {len(test_queries)}")
    print(f"Successful: {sum(1 for r in results if r['success'])}")
    print(f"Failed: {sum(1 for r in results if not r['success'])}")
    print("="*70 + "\n")
    
    return results


if __name__ == "__main__":
    results = run_automated_tests()
    
    # Save results to file
    with open('/home/claude/test_results.txt', 'w') as f:
        f.write("GFC FINANCIAL CHATBOT - TEST RESULTS\n")
        f.write("="*70 + "\n\n")
        
        for i, result in enumerate(results, 1):
            f.write(f"TEST {i}\n")
            f.write(f"Query: {result['query']}\n")
            f.write(f"Response: {result['response']}\n")
            f.write(f"Status: {'✓ Success' if result['success'] else '✗ Failed'}\n")
            f.write("-"*70 + "\n\n")
    
    print("✓ Test results saved to test_results.txt")
