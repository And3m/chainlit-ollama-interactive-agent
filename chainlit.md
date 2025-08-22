# 🚀 Professional AI Chat Assistant

<style>
/* Professional Header Styling */
.header-container {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 40px 20px;
  border-radius: 20px;
  color: white;
  text-align: center;
  margin: 20px 0;
  position: relative;
  box-shadow: 0 10px 30px rgba(0,0,0,0.2);
}

.social-icons {
  position: absolute;
  top: 20px;
  right: 25px;
  display: flex;
  gap: 15px;
  align-items: center;
}

.social-icon {
  background: rgba(255,255,255,0.2);
  padding: 10px;
  border-radius: 50%;
  transition: all 0.3s ease;
  text-decoration: none;
}

.social-icon:hover {
  background: rgba(255,255,255,0.4);
  transform: scale(1.1);
}

.status-badges {
  display: flex;
  justify-content: center;
  gap: 15px;
  margin-top: 25px;
  flex-wrap: wrap;
}

.badge {
  background: rgba(255,255,255,0.2);
  padding: 8px 16px;
  border-radius: 25px;
  font-size: 0.9em;
  backdrop-filter: blur(10px);
}

/* Command Cards */
.command-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
  gap: 25px;
  margin: 30px 0;
}

.command-card {
  background: linear-gradient(145deg, #f8f9fa, #e9ecef);
  border: none;
  border-radius: 15px;
  padding: 25px;
  text-align: center;
  box-shadow: 0 8px 25px rgba(0,0,0,0.1);
  transition: all 0.3s ease;
}

.command-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 15px 35px rgba(0,0,0,0.15);
}

/* Feature Grid */
.feature-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 20px;
  margin: 30px 0;
}

.feature-card {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 20px;
  border-radius: 12px;
  transition: all 0.3s ease;
}

.feature-card:hover {
  transform: translateX(5px);
}

.feature-1 { background: linear-gradient(135deg, #e8f5e8, #c8e6c9); }
.feature-2 { background: linear-gradient(135deg, #e3f2fd, #bbdefb); }
.feature-3 { background: linear-gradient(135deg, #fff3e0, #ffcc02); }
.feature-4 { background: linear-gradient(135deg, #fce4ec, #f8bbd9); }

/* Developer Section */
.developer-section {
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
  padding: 30px;
  border-radius: 20px;
  text-align: center;
  margin: 30px 0;
}

.social-buttons {
  display: flex;
  justify-content: center;
  gap: 15px;
  flex-wrap: wrap;
  margin: 20px 0;
}

.social-btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 12px 20px;
  text-decoration: none;
  border-radius: 30px;
  font-weight: bold;
  transition: all 0.3s ease;
  color: white;
}

.social-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(0,0,0,0.2);
}

.github-btn { background: linear-gradient(45deg, #333, #555); }
.twitter-btn { background: linear-gradient(45deg, #1DA1F2, #0d8bd9); }
.linkedin-btn { background: linear-gradient(45deg, #0077B5, #005885); }

/* README Button */
.readme-button {
  position: fixed;
  bottom: 25px;
  right: 25px;
  z-index: 1000;
}

.readme-btn {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 15px 20px;
  background: linear-gradient(45deg, #FF6B6B, #4ECDC4);
  color: white;
  text-decoration: none;
  border-radius: 30px;
  font-weight: bold;
  box-shadow: 0 6px 20px rgba(0,0,0,0.3);
  transition: all 0.3s ease;
}

.readme-btn:hover {
  transform: scale(1.05);
  box-shadow: 0 8px 25px rgba(0,0,0,0.4);
}
</style>

<div class="header-container">
  <!-- Social Icons -->
  <div class="social-icons">
    <a href="https://github.com/And3m" target="_blank" class="social-icon">
      <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/github/github-original.svg" alt="GitHub" style="width: 28px; height: 28px; filter: invert(1);">
    </a>
    <a href="https://x.com/vjandem" target="_blank" class="social-icon">
      <img src="https://upload.wikimedia.org/wikipedia/commons/c/ce/X_logo_2023.svg" alt="X" style="width: 24px; height: 24px; filter: invert(1);">
    </a>
    <a href="https://www.linkedin.com/in/vijay-andem-b2092223/" target="_blank" class="social-icon">
      <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/linkedin/linkedin-original.svg" alt="LinkedIn" style="width: 28px; height: 28px;">
    </a>
  </div>

  <h1 style="margin: 0 0 15px 0; font-size: 3em; font-weight: bold;">🤖 Interactive AI Assistant</h1>
  <p style="margin: 0; font-size: 1.3em; opacity: 0.95;">Professional AI Chat with Comprehensive Responses & Real-time Monitoring</p>
  
  <!-- Status Badges -->
  <div class="status-badges">
    <span class="badge">🔋 Model: Llama 3.2 3B</span>
    <span class="badge">⚡ Max: 2048 tokens</span>
    <span class="badge">🛡️ 100% Local & Private</span>
    <span class="badge">🚀 Real-time Streaming</span>
  </div>
</div>

---

## 🎯 Interactive Commands

<div class="command-grid">
  <div class="command-card">
    <h3 style="color: #495057; margin: 0 0 15px 0; font-size: 1.5em;">📊 `/status`</h3>
    <p style="color: #6c757d; margin: 0; line-height: 1.6;">Get live system dashboard with CPU usage, memory statistics, session analytics, and real-time performance metrics</p>
  </div>
  
  <div class="command-card">
    <h3 style="color: #495057; margin: 0 0 15px 0; font-size: 1.5em;">📈 `/metrics`</h3>
    <p style="color: #6c757d; margin: 0; line-height: 1.6;">View detailed performance analytics, conversation statistics, token generation speed, and optimization data</p>
  </div>
  
  <div class="command-card">
    <h3 style="color: #495057; margin: 0 0 15px 0; font-size: 1.5em;">❓ `/help`</h3>
    <p style="color: #6c757d; margin: 0; line-height: 1.6;">Access complete feature guide, usage instructions, and comprehensive documentation</p>
  </div>
</div>

---

## ✨ Key Features

<div class="feature-grid">
  <div class="feature-card feature-1">
    <span style="font-size: 2em;">🚀</span>
    <div>
      <strong style="font-size: 1.2em;">Real-time Streaming</strong>
      <br><small style="color: #666;">Live response generation with status updates</small>
    </div>
  </div>
  
  <div class="feature-card feature-2">
    <span style="font-size: 2em;">📊</span>
    <div>
      <strong style="font-size: 1.2em;">Performance Analytics</strong>
      <br><small style="color: #666;">Comprehensive monitoring & optimization</small>
    </div>
  </div>
  
  <div class="feature-card feature-3">
    <span style="font-size: 2em;">🔧</span>
    <div>
      <strong style="font-size: 1.2em;">Interactive Commands</strong>
      <br><small style="color: #666;">Built-in system tools & utilities</small>
    </div>
  </div>
  
  <div class="feature-card feature-4">
    <span style="font-size: 2em;">🎯</span>
    <div>
      <strong style="font-size: 1.2em;">Comprehensive Responses</strong>
      <br><small style="color: #666;">Up to 2048 tokens for detailed explanations</small>
    </div>
  </div>
</div>

---

## 🚀 Quick Start Guide

### 💬 **Chat Examples:**
1. **Simple Greeting**: "Hello" → Get a warm, friendly response
2. **Detailed Explanation**: "Explain machine learning algorithms in detail"
3. **Technical Question**: "How do neural networks process information?"

### 🔧 **System Commands:**
- **`/status`** → Live system dashboard & session info
- **`/metrics`** → Performance analytics & statistics  
- **`/help`** → Complete feature guide

---

<!-- Fixed README Button -->
<div class="readme-button">
  <a href="https://github.com/And3m/chainlit-ollama-interactive-agent/blob/main/README.md" target="_blank" class="readme-btn">
    📖 README
  </a>
</div>

---

## 👨‍💻 About the Developer

<div class="developer-section">
  <h3 style="color: #2c3e50; margin: 0 0 10px 0; font-size: 2em;">🚀 Created by **Vijay Andem**</h3>
  <p style="color: #34495e; margin: 0 0 25px 0; font-size: 1.2em;">Passionate developer crafting innovative AI solutions</p>
  
  <div class="social-buttons">
    <a href="https://github.com/And3m" target="_blank" class="social-btn github-btn">
      🐙 GitHub Profile
    </a>
    <a href="https://x.com/vjandem" target="_blank" class="social-btn twitter-btn">
      🐦 Follow on X
    </a>
    <a href="https://www.linkedin.com/in/vijay-andem-b2092223/" target="_blank" class="social-btn linkedin-btn">
      💼 LinkedIn Connect
    </a>
  </div>
  
  <div style="margin-top: 25px; padding-top: 20px; border-top: 2px solid #bdc3c7;">
    <p style="color: #7f8c8d; margin: 0; font-size: 0.9em;">© 2024 Vijay Andem - Interactive Comprehensive Chat Agent</p>
    <p style="color: #95a5a6; margin: 5px 0 0 0; font-size: 0.8em;">Built with ❤️ using Chainlit • Ollama • Python</p>
  </div>
</div>

---

## 🎉 **Ready to Start?**

**Your professional AI assistant is ready!** Simply start typing below to begin your conversation. 

Try asking detailed questions to experience the comprehensive 2048-token responses, or use the interactive commands for system information and analytics.

*Example: "Explain the concept of artificial intelligence in detail" or type `/status`*