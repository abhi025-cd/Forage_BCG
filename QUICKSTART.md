# Quick Start Guide - GFC Financial Chatbot

## 🚀 Getting Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Chatbot
```bash
python financial_chatbot.py
```

### Step 3: Start Asking Questions!
Try these example queries:
- "What is the total revenue for Microsoft?"
- "How has net income changed for Tesla last year?"
- "Compare all companies"

---

## 📊 What Can This Chatbot Do?

### Financial Metrics Available:
✅ Total Revenue  
✅ Net Income & Changes  
✅ Revenue Growth Rates  
✅ Asset Information  
✅ Cash Flow Analysis  
✅ Company Comparisons  

### Supported Companies:
- Microsoft
- Tesla
- Apple

---

## 💡 Sample Conversation

```
You: Hello
Bot: Hello! I'm your AI Financial Assistant for GFC...

You: What is the total revenue for Microsoft?
Bot: The total revenue for Microsoft in 2025 is $281,724M.

You: How has net income changed for Tesla last year?
Bot: The net income for Tesla has decreased by $3,297M (-46.5%) 
     from 2024 to 2025. It went from $7,091M to $3,794M.

You: Compare all companies
Bot: [Shows detailed comparison of Microsoft, Tesla, and Apple]
```

---

## 🧪 Running Tests

To verify the chatbot works correctly:
```bash
python test_chatbot.py
```

Expected output: All 9 tests should pass ✓

---

## ❓ Getting Help

Type any of these in the chatbot:
- `help`
- `what can you do`

The bot will show you all available query types!

---

## 🔧 Troubleshooting

**Problem**: "ModuleNotFoundError: No module named 'pandas'"  
**Solution**: Run `pip install pandas`

**Problem**: "FileNotFoundError: financial_data.csv"  
**Solution**: Ensure the CSV file is in the correct location (see README.md)

**Problem**: Chatbot doesn't understand my query  
**Solution**: Try using keywords like "revenue", "net income", "growth", "assets", "cash flow"

---

## 📁 File Structure

```
financial_chatbot/
├── financial_chatbot.py  ← Main chatbot script
├── test_chatbot.py       ← Test suite
├── README.md             ← Full documentation
├── QUICKSTART.md         ← This file
└── requirements.txt      ← Dependencies
```

---

## 🎯 Next Steps

1. ✅ Run the automated tests
2. ✅ Try all example queries
3. ✅ Explore different company combinations
4. ✅ Check the full README.md for detailed documentation

---

**Ready to analyze financial data? Let's go! 🚀**
