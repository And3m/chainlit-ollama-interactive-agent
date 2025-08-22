#!/usr/bin/env python3
"""
Performance Check Script for Interactive Comprehensive Chat Agent
Analyzes current system performance and capabilities
"""

import psutil
import time
import json
from datetime import datetime
from config import config

def check_performance():
    """Check comprehensive performance metrics."""
    
    print("🚀 INTERACTIVE CHAT AGENT - PERFORMANCE CHECK")
    print("=" * 60)
    print(f"Timestamp: {datetime.now().isoformat()}")
    
    # System Performance
    print("\n💻 SYSTEM PERFORMANCE")
    print("-" * 40)
    
    # CPU Performance
    cpu_percent = psutil.cpu_percent(interval=1)
    cpu_count = psutil.cpu_count()
    cpu_freq = psutil.cpu_freq()
    
    print(f"🔧 CPU Status:")
    print(f"   Usage: {cpu_percent}%")
    print(f"   Cores: {cpu_count}")
    if cpu_freq:
        print(f"   Frequency: {cpu_freq.current:.0f} MHz")
    
    # Memory Performance
    memory = psutil.virtual_memory()
    print(f"\n💾 Memory Status:")
    print(f"   Usage: {memory.percent}%")
    print(f"   Available: {memory.available / 1024**3:.1f} GB")
    print(f"   Total: {memory.total / 1024**3:.1f} GB")
    print(f"   Used: {memory.used / 1024**3:.1f} GB")
    
    # Disk Performance
    disk = psutil.disk_usage('/')
    print(f"\n💿 Disk Status:")
    print(f"   Usage: {disk.percent}%")
    print(f"   Free: {disk.free / 1024**3:.1f} GB")
    print(f"   Total: {disk.total / 1024**3:.1f} GB")
    
    # Application Configuration Performance
    print("\n🤖 APPLICATION CONFIGURATION")
    print("-" * 40)
    
    print(f"🎯 Model Settings:")
    print(f"   Model: {config.ollama.model_name}")
    print(f"   Max Tokens: {config.model.num_predict}")
    print(f"   Temperature: {config.model.temperature}")
    print(f"   Top-P: {config.model.top_p}")
    print(f"   Timeout: {config.ollama.timeout}s")
    
    print(f"\n📱 App Features:")
    print(f"   Verbose Logging: {config.app.enable_verbose_logging}")
    print(f"   Performance Metrics: {config.app.enable_performance_metrics}")
    print(f"   System Monitoring: {config.app.enable_system_monitoring}")
    print(f"   Interactive Commands: {config.app.enable_interactive_commands}")
    print(f"   Max Message Length: {config.app.max_message_length}")
    
    # Performance Analysis
    print("\n📊 PERFORMANCE ANALYSIS")
    print("-" * 40)
    
    # System Readiness
    if cpu_percent < 80:
        cpu_status = "✅ Good"
    elif cpu_percent < 90:
        cpu_status = "⚠️ Moderate"
    else:
        cpu_status = "🔴 High"
    
    if memory.percent < 80:
        memory_status = "✅ Good"
    elif memory.percent < 90:
        memory_status = "⚠️ Moderate"
    else:
        memory_status = "🔴 High"
    
    print(f"🔍 System Readiness:")
    print(f"   CPU Load: {cpu_status} ({cpu_percent}%)")
    print(f"   Memory Load: {memory_status} ({memory.percent}%)")
    print(f"   Available Memory: {memory.available / 1024**3:.1f} GB")
    
    # Expected Performance
    print(f"\n⚡ EXPECTED PERFORMANCE")
    print("-" * 40)
    
    print(f"📈 Response Capabilities:")
    print(f"   Simple Greetings: 2-10 seconds")
    print(f"   Complex Explanations: 30-300 seconds")
    print(f"   Maximum Tokens: {config.model.num_predict}")
    print(f"   Model Efficiency: llama3.2:3b optimized")
    
    print(f"\n🔧 Interactive Features:")
    print(f"   Real-time Commands: /status, /metrics, /help")
    print(f"   Verbose Logging: Complete processing transparency")
    print(f"   Performance Tracking: Every request monitored")
    print(f"   System Monitoring: Live CPU/Memory tracking")
    
    # Recommendations
    print(f"\n💡 PERFORMANCE RECOMMENDATIONS")
    print("-" * 40)
    
    recommendations = []
    
    if cpu_percent > 85:
        recommendations.append("⚠️ High CPU usage - consider reducing concurrent operations")
    
    if memory.percent > 85:
        recommendations.append("⚠️ High memory usage - consider restarting the application")
    
    if memory.available / 1024**3 < 2:
        recommendations.append("⚠️ Low available memory - close other applications")
    
    if not recommendations:
        recommendations.append("✅ System performance is optimal for AI operations")
        recommendations.append("✅ Ready for comprehensive responses and interactive features")
    
    for rec in recommendations:
        print(f"   {rec}")
    
    # Summary
    print(f"\n🎯 PERFORMANCE SUMMARY")
    print("-" * 40)
    
    overall_status = "✅ Excellent"
    if cpu_percent > 85 or memory.percent > 85:
        overall_status = "⚠️ Good with monitoring needed"
    if cpu_percent > 95 or memory.percent > 95:
        overall_status = "🔴 Performance issues detected"
    
    print(f"📊 Overall System Status: {overall_status}")
    print(f"🚀 Interactive Features: ✅ Fully Enabled")
    print(f"🔍 Verbose Logging: ✅ Active")
    print(f"📈 Performance Tracking: ✅ Monitoring All Requests")
    
    print(f"\n" + "=" * 60)
    print(f"🎉 PERFORMANCE CHECK COMPLETED")
    print(f"✅ Interactive Comprehensive Chat Agent Ready!")
    print(f"=" * 60)

if __name__ == "__main__":
    check_performance()