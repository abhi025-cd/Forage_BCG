"""
AI-Powered Financial Chatbot for GFC
Author: BCG Tech Development Team
Purpose: Transform financial data into interactive insights through conversational AI
"""

import pandas as pd
import json
from datetime import datetime


class FinancialChatbot:
    """
    A rule-based financial chatbot that provides insights on company financial data.
    Supports predefined queries with intelligent responses based on actual financial metrics.
    """
    
    def __init__(self, data_path):
        """Initialize the chatbot with financial data."""
        self.data_path = data_path
        self.data = None
        self.conversation_history = []
        self.load_data()
        
    def load_data(self):
        """Load and prepare financial data for analysis."""
        try:
            self.data = pd.read_csv(self.data_path)
            print("✓ Financial data loaded successfully")
            print(f"✓ Data contains {len(self.data)} records for {self.data['Company'].nunique()} companies")
        except Exception as e:
            print(f"✗ Error loading data: {e}")
            self.data = None
    
    def get_company_data(self, company_name):
        """Retrieve data for a specific company."""
        if self.data is None:
            return None
        return self.data[self.data['Company'].str.lower() == company_name.lower()]
    
    def calculate_revenue_growth(self, company_name):
        """Calculate year-over-year revenue growth."""
        company_data = self.get_company_data(company_name)
        if company_data is None or len(company_data) < 2:
            return None
        
        company_data = company_data.sort_values('Year')
        latest_revenue = company_data.iloc[-1]['Total Revenue']
        previous_revenue = company_data.iloc[-2]['Total Revenue']
        growth = ((latest_revenue - previous_revenue) / previous_revenue) * 100
        
        return {
            'latest_year': int(company_data.iloc[-1]['Year']),
            'previous_year': int(company_data.iloc[-2]['Year']),
            'latest_revenue': latest_revenue,
            'previous_revenue': previous_revenue,
            'growth_percentage': growth
        }
    
    def calculate_net_income_change(self, company_name):
        """Calculate change in net income."""
        company_data = self.get_company_data(company_name)
        if company_data is None or len(company_data) < 2:
            return None
        
        company_data = company_data.sort_values('Year')
        latest_income = company_data.iloc[-1]['Net Income']
        previous_income = company_data.iloc[-2]['Net Income']
        change = latest_income - previous_income
        change_percentage = (change / previous_income) * 100 if previous_income != 0 else 0
        
        return {
            'latest_year': int(company_data.iloc[-1]['Year']),
            'previous_year': int(company_data.iloc[-2]['Year']),
            'latest_income': latest_income,
            'previous_income': previous_income,
            'change': change,
            'change_percentage': change_percentage
        }
    
    def get_latest_metrics(self, company_name):
        """Get the most recent financial metrics for a company."""
        company_data = self.get_company_data(company_name)
        if company_data is None or len(company_data) == 0:
            return None
        
        latest = company_data.sort_values('Year').iloc[-1]
        return {
            'year': int(latest['Year']),
            'revenue': latest['Total Revenue'],
            'net_income': latest['Net Income'],
            'assets': latest['Total Assets'],
            'liabilities': latest['Total Liabilities'],
            'cash_flow': latest['Cash Flow from Operating Activities']
        }
    
    def compare_companies(self, metric='Total Revenue'):
        """Compare all companies on a specific metric for the latest year."""
        if self.data is None:
            return None
        
        latest_data = self.data.sort_values('Year').groupby('Company').tail(1)
        return latest_data[['Company', 'Year', metric]].sort_values(metric, ascending=False)
    
    def format_currency(self, amount):
        """Format numbers as currency in millions."""
        return f"${amount:,.0f}M"
    
    def process_query(self, user_input):
        """
        Process user queries using rule-based logic.
        This is the core chatbot function that matches queries to responses.
        """
        user_input = user_input.strip().lower()
        self.conversation_history.append({"user": user_input, "timestamp": datetime.now()})
        
        # Extract company name from query if present
        companies = ['microsoft', 'tesla', 'apple']
        detected_company = None
        for company in companies:
            if company in user_input:
                detected_company = company.title()
                break
        
        # Rule 1: Total Revenue Query
        if 'total revenue' in user_input or 'revenue' in user_input:
            if detected_company:
                metrics = self.get_latest_metrics(detected_company)
                if metrics:
                    response = f"The total revenue for {detected_company} in {metrics['year']} is {self.format_currency(metrics['revenue'])}."
                else:
                    response = f"Sorry, I don't have revenue data for {detected_company}."
            else:
                comparison = self.compare_companies('Total Revenue')
                if comparison is not None:
                    response = "Here's the latest revenue comparison:\n"
                    for _, row in comparison.iterrows():
                        response += f"• {row['Company']}: {self.format_currency(row['Total Revenue'])} ({int(row['Year'])})\n"
                else:
                    response = "I couldn't retrieve revenue data."
        
        # Rule 2: Net Income Change Query
        elif 'net income' in user_input and ('change' in user_input or 'last year' in user_input):
            if detected_company:
                change_data = self.calculate_net_income_change(detected_company)
                if change_data:
                    direction = "increased" if change_data['change'] > 0 else "decreased"
                    response = f"The net income for {detected_company} has {direction} by {self.format_currency(abs(change_data['change']))} "
                    response += f"({change_data['change_percentage']:.1f}%) from {change_data['previous_year']} to {change_data['latest_year']}. "
                    response += f"It went from {self.format_currency(change_data['previous_income'])} to {self.format_currency(change_data['latest_income'])}."
                else:
                    response = f"Sorry, I don't have enough data to calculate net income changes for {detected_company}."
            else:
                response = "Please specify which company you'd like to know about: Microsoft, Tesla, or Apple."
        
        # Rule 3: Revenue Growth Query
        elif 'revenue growth' in user_input or 'growth' in user_input:
            if detected_company:
                growth_data = self.calculate_revenue_growth(detected_company)
                if growth_data:
                    direction = "grew" if growth_data['growth_percentage'] > 0 else "declined"
                    response = f"{detected_company}'s revenue {direction} by {abs(growth_data['growth_percentage']):.1f}% "
                    response += f"from {growth_data['previous_year']} to {growth_data['latest_year']}. "
                    response += f"Revenue increased from {self.format_currency(growth_data['previous_revenue'])} to "
                    response += f"{self.format_currency(growth_data['latest_revenue'])}."
                else:
                    response = f"Sorry, I don't have enough data to calculate revenue growth for {detected_company}."
            else:
                response = "Please specify which company you'd like to know about: Microsoft, Tesla, or Apple."
        
        # Rule 4: Financial Health/Assets Query
        elif 'assets' in user_input or 'financial health' in user_input or 'balance sheet' in user_input:
            if detected_company:
                metrics = self.get_latest_metrics(detected_company)
                if metrics:
                    response = f"{detected_company}'s financial position in {metrics['year']}:\n"
                    response += f"• Total Assets: {self.format_currency(metrics['assets'])}\n"
                    response += f"• Total Liabilities: {self.format_currency(metrics['liabilities'])}\n"
                    equity = metrics['assets'] - metrics['liabilities']
                    response += f"• Shareholders' Equity: {self.format_currency(equity)}\n"
                    debt_to_asset_ratio = (metrics['liabilities'] / metrics['assets']) * 100
                    response += f"• Debt-to-Asset Ratio: {debt_to_asset_ratio:.1f}%"
                else:
                    response = f"Sorry, I don't have balance sheet data for {detected_company}."
            else:
                response = "Please specify which company you'd like to know about: Microsoft, Tesla, or Apple."
        
        # Rule 5: Cash Flow Query
        elif 'cash flow' in user_input or 'operating cash' in user_input:
            if detected_company:
                metrics = self.get_latest_metrics(detected_company)
                if metrics:
                    response = f"{detected_company}'s cash flow from operating activities in {metrics['year']} is "
                    response += f"{self.format_currency(metrics['cash_flow'])}. "
                    cash_flow_margin = (metrics['cash_flow'] / metrics['revenue']) * 100
                    response += f"This represents a {cash_flow_margin:.1f}% operating cash flow margin."
                else:
                    response = f"Sorry, I don't have cash flow data for {detected_company}."
            else:
                response = "Please specify which company you'd like to know about: Microsoft, Tesla, or Apple."
        
        # Rule 6: Company Comparison
        elif 'compare' in user_input or 'comparison' in user_input:
            response = "Financial Comparison of All Companies (Latest Year):\n\n"
            for company in companies:
                metrics = self.get_latest_metrics(company.title())
                if metrics:
                    response += f"{company.upper()}:\n"
                    response += f"  Revenue: {self.format_currency(metrics['revenue'])}\n"
                    response += f"  Net Income: {self.format_currency(metrics['net_income'])}\n"
                    response += f"  Cash Flow: {self.format_currency(metrics['cash_flow'])}\n\n"
        
        # Rule 7: Help/Available Queries
        elif 'help' in user_input or 'what can you do' in user_input or 'queries' in user_input:
            response = self.get_help_message()
        
        # Rule 8: Greeting
        elif any(greeting in user_input for greeting in ['hello', 'hi', 'hey', 'good morning', 'good afternoon']):
            response = "Hello! I'm your AI Financial Assistant for GFC. I can help you analyze financial data for Microsoft, Tesla, and Apple. "
            response += "Ask me about revenue, net income, cash flow, or assets for any of these companies. Type 'help' to see all available queries."
        
        # Default: Unrecognized Query
        else:
            response = "I'm sorry, I don't understand that query. I can help you with:\n"
            response += "• Total revenue for a company\n"
            response += "• Net income changes\n"
            response += "• Revenue growth\n"
            response += "• Assets and financial health\n"
            response += "• Cash flow information\n"
            response += "• Company comparisons\n\n"
            response += "Please try asking about Microsoft, Tesla, or Apple. Type 'help' for example queries."
        
        self.conversation_history[-1]["bot"] = response
        return response
    
    def get_help_message(self):
        """Return help message with available queries."""
        help_text = """
🤖 GFC Financial Chatbot - Available Queries:

REVENUE QUERIES:
• "What is the total revenue for Microsoft?"
• "Show me Apple's revenue"
• "Compare revenue across all companies"

NET INCOME QUERIES:
• "How has net income changed for Tesla last year?"
• "What's the net income change for Apple?"

GROWTH QUERIES:
• "What is Microsoft's revenue growth?"
• "Show me Tesla's growth rate"

FINANCIAL HEALTH QUERIES:
• "What are Apple's assets?"
• "Show me Microsoft's financial health"
• "What's Tesla's balance sheet?"

CASH FLOW QUERIES:
• "What is Microsoft's cash flow?"
• "Show me operating cash flow for Apple"

COMPARISON QUERIES:
• "Compare all companies"
• "Show me a comparison of Microsoft, Tesla, and Apple"

💡 Tip: You can ask about Microsoft, Tesla, or Apple in any query!
"""
        return help_text
    
    def run_interactive_mode(self):
        """Run the chatbot in interactive command-line mode."""
        print("\n" + "="*70)
        print("🤖 GFC AI-Powered Financial Chatbot")
        print("="*70)
        print("\nWelcome! I'm your financial analysis assistant.")
        print("I can help you explore financial data for Microsoft, Tesla, and Apple.")
        print("\nType 'help' to see available queries, or 'quit' to exit.\n")
        
        while True:
            try:
                user_input = input("You: ").strip()
                
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("\nBot: Thank you for using GFC Financial Chatbot. Goodbye!")
                    break
                
                if not user_input:
                    continue
                
                response = self.process_query(user_input)
                print(f"\nBot: {response}\n")
                
            except KeyboardInterrupt:
                print("\n\nBot: Session interrupted. Goodbye!")
                break
            except Exception as e:
                print(f"\nBot: An error occurred: {e}\n")


def main():
    """Main function to run the chatbot."""
    # Initialize chatbot with the financial data
    chatbot = FinancialChatbot('/mnt/user-data/uploads/financial_data.csv')
    
    # Run in interactive mode
    chatbot.run_interactive_mode()


if __name__ == "__main__":
    main()
