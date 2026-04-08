import google.generativeai as genai
import os

api_key = "AIzaSyCIowcDdDNFOrsfnFP442KSYKJWal3iJb0"
genai.configure(api_key=api_key)

try:
    print(f"Listing models for key: {api_key[:10]}...")
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(m.name)
except Exception as e:
    print(f"Error: {e}")
