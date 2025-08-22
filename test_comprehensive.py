#!/usr/bin/env python3
import ollama
from config import config
import time

# Test the model with different types of queries for comprehensive responses
try:
    print("Testing Comprehensive Response Capabilities...\n")
    print(f"Model: {config.ollama.model_name}")
    print(f"Max Tokens: {config.model.num_predict}")
    print(f"Temperature: {config.model.temperature}")
    print(f"Timeout: {config.ollama.timeout} seconds\n")
    
    # Test simple greeting (should be brief but warm)
    print("=" * 50)
    print("TEST 1: Simple Greeting")
    print("=" * 50)
    start_time = time.time()
    response1 = ollama.chat(
        model=config.ollama.model_name,
        messages=[
            {'role': 'system', 'content': config.model.system_prompt},
            {'role': 'user', 'content': 'Hi'}
        ],
        options=config.get_ollama_options()
    )
    end_time = time.time()
    
    print("User: Hi")
    print(f"Bot: {response1['message']['content']}")
    print(f"Response time: {end_time - start_time:.2f} seconds")
    print(f"Word count: ~{len(response1['message']['content'].split())} words\n")
    
    # Test comprehensive explanation (should be detailed)
    print("=" * 50)
    print("TEST 2: Comprehensive Explanation")
    print("=" * 50)
    start_time = time.time()
    response2 = ollama.chat(
        model=config.ollama.model_name,
        messages=[
            {'role': 'system', 'content': config.model.system_prompt},
            {'role': 'user', 'content': 'Explain Python object-oriented programming concepts in detail with examples'}
        ],
        options=config.get_ollama_options()
    )
    end_time = time.time()
    
    print("User: Explain Python object-oriented programming concepts in detail with examples")
    print(f"Bot: {response2['message']['content']}")
    print(f"Response time: {end_time - start_time:.2f} seconds")
    print(f"Word count: ~{len(response2['message']['content'].split())} words\n")
    
    # Test technical question (should be comprehensive)
    print("=" * 50)
    print("TEST 3: Technical Question")
    print("=" * 50)
    start_time = time.time()
    response3 = ollama.chat(
        model=config.ollama.model_name,
        messages=[
            {'role': 'system', 'content': config.model.system_prompt},
            {'role': 'user', 'content': 'How do neural networks work? Provide a comprehensive explanation with examples.'}
        ],
        options=config.get_ollama_options()
    )
    end_time = time.time()
    
    print("User: How do neural networks work? Provide a comprehensive explanation with examples.")
    print(f"Bot: {response3['message']['content']}")
    print(f"Response time: {end_time - start_time:.2f} seconds")
    print(f"Word count: ~{len(response3['message']['content'].split())} words\n")
    
    print("=" * 50)
    print("COMPREHENSIVE RESPONSE TEST COMPLETED")
    print("=" * 50)
    print(f"Maximum configured tokens: {config.model.num_predict}")
    print(f"System optimized for comprehensive responses")
    
except Exception as e:
    print(f"Error: {e}")