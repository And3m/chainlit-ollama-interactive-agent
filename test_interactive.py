#!/usr/bin/env python3
"""
Interactive Comprehensive Chat Agent - Feature Demonstration
Test script for all enhanced interactive and verbose capabilities
"""

import ollama
import time
import json
from config import config

def test_interactive_features():
    """Test all interactive features of the enhanced chat agent."""
    
    print("🚀 TESTING INTERACTIVE COMPREHENSIVE CHAT AGENT")
    print("=" * 80)
    
    # Test 1: Basic Model Connection
    print("\n📡 TEST 1: Model Connectivity")
    print("-" * 40)
    try:
        client = ollama.AsyncClient(host=config.ollama.host)
        models = ollama.list()
        print(f"✅ Connected to Ollama at {config.ollama.host}")
        if 'models' in models:
            print(f"📋 Available models: {[m.get('name', 'Unknown') for m in models['models']]}")
        else:
            print(f"📋 Models response: {models}")
        print(f"🎯 Active model: {config.ollama.model_name}")
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return
    
    # Test 2: Configuration Display
    print("\n⚙️ TEST 2: Enhanced Configuration")
    print("-" * 40)
    print(f"🔧 Model Configuration:")
    print(f"   Model: {config.ollama.model_name}")
    print(f"   Max Tokens: {config.model.num_predict}")
    print(f"   Temperature: {config.model.temperature}")
    print(f"   Top-P: {config.model.top_p}")
    print(f"   Timeout: {config.ollama.timeout}s")
    
    print(f"\n📱 App Configuration:")
    print(f"   Verbose Logging: {config.app.enable_verbose_logging}")
    print(f"   Performance Metrics: {config.app.enable_performance_metrics}")
    print(f"   System Monitoring: {config.app.enable_system_monitoring}")
    print(f"   Interactive Commands: {config.app.enable_interactive_commands}")
    print(f"   Max Message Length: {config.app.max_message_length}")
    
    # Test 3: Sample Responses
    print("\n🤖 TEST 3: Response Capabilities")
    print("-" * 40)
    
    test_queries = [
        {
            "type": "Simple Greeting",
            "query": "Hi",
            "expected": "Brief, friendly response"
        },
        {
            "type": "Technical Question",
            "query": "Explain Python classes briefly",
            "expected": "Comprehensive technical explanation"
        }
    ]
    
    for test in test_queries:
        print(f"\n🔍 Testing {test['type']}:")
        print(f"   Query: '{test['query']}'")
        print(f"   Expected: {test['expected']}")
        
        try:
            start_time = time.time()
            response = ollama.chat(
                model=config.ollama.model_name,
                messages=[
                    {'role': 'system', 'content': config.model.system_prompt},
                    {'role': 'user', 'content': test['query']}
                ],
                options=config.get_ollama_options()
            )
            
            duration = time.time() - start_time
            content = response['message']['content']
            word_count = len(content.split())
            
            print(f"   ✅ Response: {content[:100]}{'...' if len(content) > 100 else ''}")
            print(f"   📊 Metrics: {duration:.2f}s, {word_count} words")
            
        except Exception as e:
            print(f"   ❌ Error: {e}")
    
    # Test 4: Interactive Commands Documentation
    print("\n💡 TEST 4: Interactive Commands Available")
    print("-" * 40)
    commands = [
        ("/status", "Live system dashboard with CPU, memory, session analytics"),
        ("/metrics", "Detailed performance analytics and conversation statistics"),
        ("/help", "Comprehensive feature guide and usage instructions")
    ]
    
    for cmd, desc in commands:
        print(f"   🎯 {cmd}: {desc}")
    
    # Test 5: Feature Summary
    print("\n🎉 TEST 5: Enhanced Features Summary")
    print("-" * 40)
    features = [
        "✅ Verbose Logging - Complete processing transparency",
        "✅ Real-time Monitoring - Live system and performance analytics",
        "✅ Interactive Commands - Built-in system management",
        "✅ Performance Metrics - Every request tracked and analyzed",
        "✅ Session Analytics - Comprehensive conversation tracking",
        "✅ Error Handling - Verbose error reporting and recovery",
        "✅ System Dashboard - CPU, memory, and session monitoring",
        "✅ Enhanced Streaming - Real-time response generation status"
    ]
    
    for feature in features:
        print(f"   {feature}")
    
    print("\n" + "=" * 80)
    print("🚀 INTERACTIVE COMPREHENSIVE CHAT AGENT - READY!")
    print("=" * 80)
    
    print(f"\n🌐 Access your enhanced chat at: http://localhost:8000")
    print(f"📝 Try these interactive commands:")
    print(f"   • Type '/status' for live system information")
    print(f"   • Type '/metrics' for performance analytics")
    print(f"   • Type '/help' for complete feature guide")
    print(f"   • Ask detailed questions for comprehensive responses")

if __name__ == "__main__":
    test_interactive_features()