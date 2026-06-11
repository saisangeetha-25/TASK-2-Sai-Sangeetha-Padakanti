PROJECT 2: AUTOMATED COPYWRITING & TONE TRANSFORMER
====================================================
Name: Sai Sangeetha Padakanti
Batch: 2026
Date: 11 June, 2026

WHAT THIS PROJECT DOES:
This application takes a product description and automatically generates 
professional marketing copy for different social media platforms with 
customizable tones.

HOW TO RUN:
1. Install Python 3.7+
2. Run: pip install requests
3. Run: python copywriter.py
4. Follow the prompts

TECHNICAL FEATURES:
- Dynamic prompt template with user variables
- Platform-specific generation (Instagram, LinkedIn, X, Facebook)
- Tone transformation (funny, professional, casual)
- Integration with OpenRouter AI API

TEST CASE:
Input:
- Product: Wireless Mouse
- Platform: LinkedIn
- Tone: professional

Output:
"Boost productivity with our wireless mouse—precision, comfort, and 
reliability for modern professionals. 🖱️"

API USED: OpenRouter (deepseek/deepseek-chat-v3-0324)

PROJECT REQUIREMENTS MET:
✓ Dynamic string template compilation (PDF page 2-3)
✓ User-defined variables (Product_Name, Platform, Tone)
✓ Platform-specific output formatting
✓ Tone transformation engine
✓ Scalable content pipeline