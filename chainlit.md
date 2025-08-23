# 🚀 Enhanced Professional AI Chat Assistant

<script>
// Theme Toggle Functionality
function initThemeToggle() {
  const toggleButton = document.getElementById('theme-toggle');
  const body = document.body;
  
  // Load saved theme
  const savedTheme = localStorage.getItem('theme') || 'light';
  body.setAttribute('data-theme', savedTheme);
  updateToggleIcon(savedTheme);
  
  if (toggleButton) {
    toggleButton.addEventListener('click', () => {
      const currentTheme = body.getAttribute('data-theme');
      const newTheme = currentTheme === 'light' ? 'dark' : 'light';
      
      body.setAttribute('data-theme', newTheme);
      localStorage.setItem('theme', newTheme);
      updateToggleIcon(newTheme);
    });
  }
}

function updateToggleIcon(theme) {
  const icon = document.querySelector('.theme-toggle-icon');
  if (icon) {
    icon.textContent = theme === 'light' ? '🌙' : '☀️';
  }
}

// Performance Monitor
function initPerformanceMonitor() {
  const metricsPanel = document.getElementById('chat-metrics');
  let startTime = Date.now();
  let messageCount = 0;
  
  // Update metrics every 5 seconds
  setInterval(() => {
    const uptime = Math.floor((Date.now() - startTime) / 1000);
    updateMetric('uptime', formatTime(uptime));
    updateMetric('messages', messageCount);
    updateMetric('status', navigator.onLine ? 'Online' : 'Offline');
  }, 5000);
}

function updateMetric(id, value) {
  const element = document.getElementById(`metric-${id}`);
  if (element) {
    element.textContent = value;
  }
}

function formatTime(seconds) {
  const hours = Math.floor(seconds / 3600);
  const minutes = Math.floor((seconds % 3600) / 60);
  const secs = seconds % 60;
  return `${hours}h ${minutes}m ${secs}s`;
}

// Status Bar
function initStatusBar() {
  const statusBar = document.getElementById('status-bar');
  if (statusBar) {
    setTimeout(() => statusBar.classList.add('show'), 2000);
  }
}

// Initialize all features
document.addEventListener('DOMContentLoaded', () => {
  initThemeToggle();
  initPerformanceMonitor();
  initStatusBar();
});
</script>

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

<!-- Theme Toggle Button -->
<button id="theme-toggle" class="theme-toggle" title="Toggle Dark/Light Theme">
  <span class="theme-toggle-icon">🌙</span>
  <span class="sr-only">Toggle theme</span>
</button>

<!-- Enhanced Chat Metrics Panel -->
<div id="chat-enhancement" class="chat-enhancement">
  <h4 style="margin: 0 0 15px 0; color: #2c3e50; font-size: 1.2em;">📊 Live Metrics</h4>
  <div class="chat-metrics">
    <div class="metric-card tooltip" data-tooltip="Session uptime">
      <span id="metric-uptime" class="metric-value">0h 0m</span>
      <div class="metric-label">Uptime</div>
    </div>
    <div class="metric-card tooltip" data-tooltip="Messages exchanged">
      <span id="metric-messages" class="metric-value">0</span>
      <div class="metric-label">Messages</div>
    </div>
    <div class="metric-card tooltip" data-tooltip="Connection status">
      <span id="metric-status" class="metric-value">●</span>
      <div class="metric-label">Status</div>
    </div>
    <div class="metric-card tooltip" data-tooltip="Average response time">
      <span id="metric-response" class="metric-value">~2s</span>
      <div class="metric-label">Response</div>
    </div>
  </div>
  <div style="margin-top: 15px; text-align: center;">
    <button onclick="document.getElementById('chat-enhancement').classList.toggle('show')" 
            style="background: linear-gradient(45deg, #667eea, #764ba2); color: white; border: none; padding: 8px 16px; border-radius: 20px; cursor: pointer; font-size: 0.8em;">
      Toggle Panel
    </button>
  </div>
</div>

<!-- Enhanced Header -->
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

  <h1 style="margin: 0 0 15px 0; font-size: 3em; font-weight: bold; animation: fadeIn 1s ease-out;">🤖 Enhanced AI Assistant</h1>
  <p style="margin: 0; font-size: 1.3em; opacity: 0.95; animation: fadeIn 1s ease-out 0.3s both;">Next-Generation AI Chat with Advanced Analytics & Real-time Intelligence</p>
  
  <!-- Status Badges -->
  <div class="status-badges">
    <span class="badge tooltip" data-tooltip="Optimized for comprehensive responses">🔋 Model: Llama 3.2 3B</span>
    <span class="badge tooltip" data-tooltip="Maximum token generation capacity">⚡ Max: 2048 tokens</span>
    <span class="badge tooltip" data-tooltip="No data leaves your machine">🛡️ 100% Local & Private</span>
    <span class="badge tooltip" data-tooltip="Live response generation">🚀 Real-time Streaming</span>
    <span class="badge tooltip" data-tooltip="Advanced performance monitoring">📊 Analytics Enabled</span>
    <span class="badge tooltip" data-tooltip="Dark/Light theme support">🎨 Theme Toggle</span>
  </div>
</div>

---

## 🎯 Enhanced Interactive Commands

<div style="background: linear-gradient(135deg, #f8f9fa, #e9ecef); padding: 20px; border-radius: 15px; margin: 20px 0; border-left: 5px solid #667eea;">
  <h4 style="margin: 0 0 10px 0; color: #2c3e50;">💡 Pro Tips for Advanced Usage</h4>
  <ul style="margin: 0; color: #495057; line-height: 1.6;">
    <li><strong>Complex Queries:</strong> Ask detailed technical questions for comprehensive 2048-token responses</li>
    <li><strong>Performance Monitoring:</strong> Use <code>/metrics</code> to track response times and optimization data</li>
    <li><strong>System Health:</strong> Check <code>/status</code> for real-time CPU, memory, and session analytics</li>
    <li><strong>Theme Preference:</strong> Toggle between dark/light themes using the button in the top-right</li>
  </ul>
</div>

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

## ✨ Advanced Features & Capabilities

<!-- Feature Showcase -->
<div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; border-radius: 20px; margin: 25px 0; text-align: center;">
  <h3 style="margin: 0 0 20px 0; font-size: 1.8em;">🚀 Performance Highlights</h3>
  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; margin-top: 20px;">
    <div style="background: rgba(255,255,255,0.1); padding: 20px; border-radius: 15px; backdrop-filter: blur(10px);">
      <div style="font-size: 2.5em; margin-bottom: 10px;">⚡</div>
      <div style="font-size: 1.4em; font-weight: bold;">Sub-5s</div>
      <div style="opacity: 0.9;">Average Response Time</div>
    </div>
    <div style="background: rgba(255,255,255,0.1); padding: 20px; border-radius: 15px; backdrop-filter: blur(10px);">
      <div style="font-size: 2.5em; margin-bottom: 10px;">🧠</div>
      <div style="font-size: 1.4em; font-weight: bold;">2048</div>
      <div style="opacity: 0.9;">Maximum Tokens</div>
    </div>
    <div style="background: rgba(255,255,255,0.1); padding: 20px; border-radius: 15px; backdrop-filter: blur(10px);">
      <div style="font-size: 2.5em; margin-bottom: 10px;">📊</div>
      <div style="font-size: 1.4em; font-weight: bold;">Real-time</div>
      <div style="opacity: 0.9;">Analytics Dashboard</div>
    </div>
    <div style="background: rgba(255,255,255,0.1); padding: 20px; border-radius: 15px; backdrop-filter: blur(10px);">
      <div style="font-size: 2.5em; margin-bottom: 10px;">🔒</div>
      <div style="font-size: 1.4em; font-weight: bold;">100%</div>
      <div style="opacity: 0.9;">Local & Private</div>
    </div>
  </div>
</div>

<div class="feature-grid">
  <div class="feature-card feature-1">
    <span style="font-size: 2em;">🚀</span>
    <div>
      <strong style="font-size: 1.2em;">Real-time Streaming</strong>
      <br><small style="color: #666;">Live response generation with progress indicators</small>
    </div>
  </div>
  
  <div class="feature-card feature-2">
    <span style="font-size: 2em;">📊</span>
    <div>
      <strong style="font-size: 1.2em;">Advanced Analytics</strong>
      <br><small style="color: #666;">Live metrics, performance tracking & insights</small>
    </div>
  </div>
  
  <div class="feature-card feature-3">
    <span style="font-size: 2em;">🔧</span>
    <div>
      <strong style="font-size: 1.2em;">Smart Commands</strong>
      <br><small style="color: #666;">AI-powered system tools & interactive utilities</small>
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

## 🚀 Enhanced Quick Start Guide

### 🎨 **Interface Features:**
- **Theme Toggle**: Click the moon/sun icon in the top-right to switch between dark and light themes
- **Live Metrics**: Monitor real-time performance data in the metrics panel
- **Responsive Design**: Optimized for desktop, tablet, and mobile devices
- **Accessibility**: Full keyboard navigation and screen reader support

### 💬 **Chat Examples:**
1. **Simple Greeting**: "Hello" → Get a warm, friendly response
2. **Detailed Explanation**: "Explain machine learning algorithms in detail"
3. **Technical Question**: "How do neural networks process information?"

### 🔧 **System Commands:**
- **`/status`** → Live system dashboard & session info
- **`/metrics`** → Performance analytics & statistics  
- **`/help`** → Complete feature guide

---

<!-- Enhanced Action Buttons -->
<div class="readme-button">
  <a href="https://github.com/And3m/chainlit-ollama-interactive-agent/blob/main/README.md" target="_blank" class="readme-btn tooltip" data-tooltip="View complete documentation">
    📖 README
  </a>
</div>

<!-- Status Bar -->
<div id="status-bar" class="status-bar">
  <div class="status-item">
    <span class="status-indicator"></span>
    <span>System Ready</span>
  </div>
  <div class="status-item">
    <span>🔋 Model: Llama 3.2 3B</span>
  </div>
  <div class="status-item">
    <span>⚡ Max Tokens: 2048</span>
  </div>
  <div class="status-item">
    <span>📊 Analytics: Active</span>
  </div>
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

<script>
// Ensure enhanced features are loaded
if (typeof document !== 'undefined') {
  console.log('🚀 Enhanced AI Chat Assistant - Loading...');
  
  // Load additional script if not already loaded
  if (!window.aiAssistantApp && !document.querySelector('script[src*="/static/script.js"]')) {
    const script = document.createElement('script');
    script.src = '/static/script.js';
    script.onload = () => console.log('✅ Enhanced features loaded');
    script.onerror = () => console.log('⚠️ Enhanced features fallback');
    document.head.appendChild(script);
  }
  
  // Initialize theme immediately
  const savedTheme = localStorage.getItem('ai-chat-theme') || 
    (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
  document.documentElement.setAttribute('data-theme', savedTheme);
  
  console.log(`🎨 Theme initialized: ${savedTheme}`);
}
</script>