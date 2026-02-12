# GFC AI-Powered Financial Chatbot

## Project Overview

This chatbot prototype is designed for Global Finance Corporation (GFC) to transform complex financial data into interactive, insightful conversations. Built as part of BCG's technology development initiative, this AI assistant provides instant access to financial metrics for Microsoft, Tesla, and Apple.

---

## Features

### ✅ Implemented Functionality

1. **Revenue Analysis**
   - Total revenue queries for individual companies
   - Revenue comparison across all companies
   - Year-over-year revenue growth calculations

2. **Net Income Tracking**
   - Current net income figures
   - Historical net income changes
   - Percentage change calculations

3. **Financial Health Assessment**
   - Total assets and liabilities
   - Shareholders' equity calculations
   - Debt-to-asset ratio analysis

4. **Cash Flow Analysis**
   - Operating cash flow reporting
   - Cash flow margin calculations

5. **Company Comparisons**
   - Side-by-side financial comparisons
   - Multi-metric analysis

6. **User Assistance**
   - Intelligent help system
   - Query suggestions
   - Error handling with guidance

---

## Technical Architecture

### Rule-Based Logic System

The chatbot uses a sophisticated if-else logic system to match user queries with predefined responses:

```python
if 'revenue' in user_input:
    # Handle revenue queries
elif 'net income' in user_input:
    # Handle net income queries
elif 'growth' in user_input:
    # Handle growth queries
# ... additional rules
```

### Data Integration

- **Data Source**: CSV file containing financial metrics
- **Data Format**: Structured with columns for Company, Year, Revenue, Net Income, Assets, Liabilities, and Cash Flow
- **Data Access**: Pandas DataFrame for efficient querying and analysis

### State Management

- Conversation history tracking
- Context preservation across queries
- Timestamp logging for audit trail

---

## Supported Queries

### 1. Revenue Queries
- `"What is the total revenue for Microsoft?"`
- `"Show me Apple's revenue"`
- `"What is Tesla's revenue?"`

### 2. Net Income Queries
- `"How has net income changed for Tesla last year?"`
- `"What's the net income change for Apple?"`
- `"Show me Microsoft's net income"`

### 3. Growth Queries
- `"What is Microsoft's revenue growth?"`
- `"Show me Tesla's growth rate"`
- `"What's Apple's revenue growth?"`

### 4. Financial Health Queries
- `"What are Apple's assets?"`
- `"Show me Microsoft's financial health"`
- `"What's Tesla's balance sheet?"`

### 5. Cash Flow Queries
- `"What is Microsoft's cash flow?"`
- `"Show me operating cash flow for Apple"`
- `"What's Tesla's cash flow?"`

### 6. Comparison Queries
- `"Compare all companies"`
- `"Show me a comparison"`

### 7. Help & Information
- `"Help"`
- `"What can you do?"`

---

## Installation & Setup

### Prerequisites
```bash
Python 3.7+
pandas library
```

### Installation Steps

1. **Install Required Libraries**
```bash
pip install pandas
```

2. **Prepare Data File**
   - Ensure `financial_data.csv` is in the correct location
   - Format: Company, Year, Total Revenue, Net Income, Total Assets, Total Liabilities, Cash Flow from Operating Activities

3. **Run the Chatbot**
```bash
python financial_chatbot.py
```

---

## Usage Examples

### Example 1: Revenue Query
```
You: What is the total revenue for Microsoft?
Bot: The total revenue for Microsoft in 2025 is $281,724M.
```

### Example 2: Net Income Change
```
You: How has net income changed for Tesla last year?
Bot: The net income for Tesla has decreased by $3,297M (-46.5%) from 2024 to 2025. 
     It went from $7,091M to $3,794M.
```

### Example 3: Financial Health
```
You: Show me Microsoft's financial health
Bot: Microsoft's financial position in 2025:
     • Total Assets: $619,003M
     • Total Liabilities: $275,524M
     • Shareholders' Equity: $343,479M
     • Debt-to-Asset Ratio: 44.5%
```

### Example 4: Company Comparison
```
You: Compare all companies
Bot: Financial Comparison of All Companies (Latest Year):

     MICROSOFT:
       Revenue: $281,724M
       Net Income: $101,832M
       Cash Flow: $136,162M

     TESLA:
       Revenue: $94,827M
       Net Income: $3,794M
       Cash Flow: $14,747M

     APPLE:
       Revenue: $416,161M
       Net Income: $112,010M
       Cash Flow: $111,482M
```

---

## Testing

### Automated Test Suite

A comprehensive test suite is included (`test_chatbot.py`) that validates:
- All predefined query types
- Error handling for invalid queries
- Data retrieval accuracy
- Response formatting

### Running Tests
```bash
python test_chatbot.py
```

### Test Results
All 9 automated tests pass successfully, covering:
- Greeting responses
- Revenue queries
- Net income analysis
- Growth calculations
- Financial health reports
- Cash flow information
- Company comparisons
- Invalid query handling

---

## Limitations

### Current Constraints

1. **Predefined Queries Only**
   - The chatbot responds only to specific query patterns
   - Natural language understanding is limited to keyword matching
   - Cannot handle complex or multi-part questions

2. **Limited Company Coverage**
   - Currently supports only Microsoft, Tesla, and Apple
   - Data limited to years 2023-2025

3. **Static Data**
   - Uses pre-loaded CSV data
   - No real-time data integration
   - Manual data updates required

4. **No Learning Capability**
   - Responses are rule-based, not learned
   - Cannot improve from user interactions
   - No personalization features

5. **Text-Only Interface**
   - No graphical visualizations
   - No export capabilities
   - Command-line interface only

### Technical Limitations

1. **Simple Pattern Matching**
   - Uses basic string matching for query detection
   - Cannot understand synonyms or variations
   - Requires specific keywords

2. **No Context Awareness**
   - Cannot maintain conversation context
   - Each query is processed independently
   - No follow-up question handling

3. **Limited Error Recovery**
   - Basic error messages only
   - Cannot suggest corrections
   - No fuzzy matching for typos

---

## Future Enhancements

### Planned Improvements

1. **Natural Language Processing (NLP)**
   - Integration with spaCy or NLTK
   - Intent recognition
   - Entity extraction
   - Synonym handling

2. **Machine Learning Integration**
   - Predictive analytics
   - Trend forecasting
   - Anomaly detection
   - Personalized recommendations

3. **Enhanced Data Integration**
   - Real-time API connections
   - Database integration
   - Multi-source data aggregation
   - Automated data updates

4. **Advanced Visualizations**
   - Chart generation
   - Interactive dashboards
   - Export to PDF/Excel
   - Custom report creation

5. **Conversational AI**
   - Context-aware conversations
   - Follow-up question handling
   - Multi-turn dialogue management
   - Clarification requests

6. **Web Interface**
   - Flask/Django web application
   - REST API endpoints
   - Mobile responsiveness
   - User authentication

---

## File Structure

```
financial_chatbot/
│
├── financial_chatbot.py      # Main chatbot implementation
├── test_chatbot.py           # Automated test suite
├── test_results.txt          # Test execution results
├── README.md                 # This documentation
└── financial_data.csv        # Financial data (user provided)
```

---

## Development Team

- **Developer**: BCG Technology Team
- **Project Manager**: Aisha
- **Client**: Global Finance Corporation (GFC)
- **Purpose**: Financial data analysis automation

---

## Support & Contact

For questions, issues, or enhancement requests, please contact the BCG development team.

---

## Version History

**Version 1.0** (Current)
- Initial release
- Basic rule-based query handling
- Support for 3 companies (Microsoft, Tesla, Apple)
- 6 query categories
- Automated testing suite

---

## License

This is a proprietary project developed for GFC by BCG. All rights reserved.

---

## Acknowledgments

Special thanks to:
- Aisha for project guidance and requirements definition
- GFC stakeholders for use case identification
- BCG NLP team for future enhancement planning
- BCG ML team for advanced analytics roadmap
- BCG UX team for interface design consultation

---

*Last Updated: February 2026*
