import asyncio
import time
import logging
import json
import psutil
import traceback
from datetime import datetime
from typing import Dict, List, Optional, Union
from pathlib import Path
import aiohttp
import aiofiles
from contextlib import asynccontextmanager
import chainlit as cl
import ollama

# Import configuration
from config import config

# Enhanced logging setup with structured logging
logging.basicConfig(
    level=getattr(logging, config.app.log_level),
    format='%(asctime)s - %(name)s - %(levelname)s - [%(funcName)s:%(lineno)d] - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('chat_agent.log', encoding='utf-8')
    ]
)
logger = logging.getLogger(__name__)

# Performance metrics storage
performance_history = []
error_history = []
system_health_checks = []

# Enhanced session tracking with verbose information
active_sessions: Dict[str, Dict] = {}
performance_metrics: List[Dict] = []

# Additional utility functions
def format_uptime(seconds: float) -> str:
    """Format uptime in human-readable format."""
    try:
        total_seconds = int(seconds)
        days = total_seconds // 86400
        hours = (total_seconds % 86400) // 3600
        minutes = (total_seconds % 3600) // 60
        secs = total_seconds % 60
        
        if days > 0:
            return f"{days}d {hours}h {minutes}m"
        elif hours > 0:
            return f"{hours}h {minutes}m {secs}s"
        elif minutes > 0:
            return f"{minutes}m {secs}s"
        else:
            return f"{secs}s"
    except Exception:
        return "Unknown"

def get_performance_summary() -> Dict:
    """Get performance summary statistics."""
    try:
        if not performance_history:
            return {'success_rate': 100, 'avg_response_time': 0, 'total_requests': 0}
        
        total_requests = len(performance_history)
        successful_requests = len([p for p in performance_history if not p.get('error')])
        success_rate = (successful_requests / total_requests) * 100 if total_requests > 0 else 100
        avg_response_time = sum(p.get('duration', 0) for p in performance_history) / total_requests
        
        return {
            'success_rate': round(success_rate, 1),
            'avg_response_time': round(avg_response_time, 2),
            'total_requests': total_requests,
            'successful_requests': successful_requests
        }
    except Exception as e:
        logger.error(f"Failed to get performance summary: {e}")
        return {'success_rate': 0, 'avg_response_time': 0, 'total_requests': 0}

def get_error_summary() -> Dict:
    """Get error summary statistics."""
    try:
        if not error_history:
            return {'total_errors': 0, 'recent_errors': 0, 'error_types': {}}
        
        # Count errors by type
        error_types = {}
        recent_errors = 0
        current_time = datetime.now()
        
        for error in error_history:
            error_type = error.get('error_type', 'Unknown')
            error_types[error_type] = error_types.get(error_type, 0) + 1
            
            # Count errors in last hour
            try:
                error_time = datetime.fromisoformat(error.get('timestamp', ''))
                if (current_time - error_time).total_seconds() < 3600:
                    recent_errors += 1
            except Exception:
                pass
        
        return {
            'total_errors': len(error_history),
            'recent_errors': recent_errors,
            'error_types': error_types,
            'most_common_error': max(error_types.items(), key=lambda x: x[1])[0] if error_types else 'None'
        }
    except Exception as e:
        logger.error(f"Failed to get error summary: {e}")
        return {'total_errors': 0, 'recent_errors': 0, 'error_types': {}}


class VerboseLogger:
    """Enhanced verbose logging utility with structured logging."""
    
    @staticmethod
    def log_system_info() -> Dict:
        """Log comprehensive system information and return metrics."""
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            
            # Try to get disk usage, fallback if permission denied
            try:
                disk = psutil.disk_usage('/')
                disk_info = {
                    'percent': disk.percent,
                    'used_gb': disk.used / 1024**3,
                    'total_gb': disk.total / 1024**3
                }
            except (OSError, PermissionError):
                disk_info = {'percent': 0, 'used_gb': 0, 'total_gb': 0, 'error': 'Permission denied'}
            
            system_metrics = {
                'timestamp': datetime.now().isoformat(),
                'cpu_percent': cpu_percent,
                'memory_percent': memory.percent,
                'memory_used_gb': memory.used / 1024**3,
                'memory_total_gb': memory.total / 1024**3,
                'disk_info': disk_info
            }
            
            logger.info(f"🖥️  SYSTEM STATUS:")
            logger.info(f"   CPU Usage: {cpu_percent}%")
            logger.info(f"   Memory: {memory.percent}% ({memory.used / 1024**3:.1f}GB / {memory.total / 1024**3:.1f}GB)")
            if not disk_info.get('error'):
                logger.info(f"   Disk Usage: {disk_info['percent']}% ({disk_info['used_gb']:.1f}GB / {disk_info['total_gb']:.1f}GB)")
            
            # Store in system health history
            system_health_checks.append(system_metrics)
            if len(system_health_checks) > 100:  # Keep last 100 entries
                system_health_checks.pop(0)
                
            return system_metrics
            
        except Exception as e:
            logger.error(f"Failed to get system info: {e}")
            return {'error': str(e), 'timestamp': datetime.now().isoformat()}
    
    @staticmethod
    def log_request_details(user_input: str, session_id: str) -> Dict:
        """Log detailed request information and return metrics."""
        try:
            request_metrics = {
                'timestamp': datetime.now().isoformat(),
                'session_id': session_id,
                'input_length': len(user_input),
                'word_count': len(user_input.split()),
                'input_preview': user_input[:100] + ('...' if len(user_input) > 100 else ''),
                'input_type': 'command' if user_input.startswith('/') else 'message'
            }
            
            logger.info(f"📥 NEW REQUEST:")
            logger.info(f"   Session: {session_id}")
            logger.info(f"   Type: {request_metrics['input_type']}")
            logger.info(f"   Input Length: {len(user_input)} characters")
            logger.info(f"   Word Count: {request_metrics['word_count']}")
            logger.info(f"   Input Preview: {request_metrics['input_preview']}")
            logger.info(f"   Timestamp: {request_metrics['timestamp']}")
            
            return request_metrics
            
        except Exception as e:
            logger.error(f"Failed to log request details: {e}")
            return {'error': str(e), 'timestamp': datetime.now().isoformat()}
    
    @staticmethod
    def log_error(error: Exception, context: str = None, session_id: str = None) -> Dict:
        """Log error with full context and traceback."""
        try:
            error_details = {
                'timestamp': datetime.now().isoformat(),
                'session_id': session_id,
                'context': context,
                'error_type': type(error).__name__,
                'error_message': str(error),
                'traceback': traceback.format_exc()
            }
            
            logger.error(f"❌ ERROR OCCURRED:")
            logger.error(f"   Context: {context}")
            logger.error(f"   Session: {session_id}")
            logger.error(f"   Type: {error_details['error_type']}")
            logger.error(f"   Message: {error_details['error_message']}")
            logger.error(f"   Traceback: {error_details['traceback']}")
            
            # Store in error history
            error_history.append(error_details)
            if len(error_history) > 50:  # Keep last 50 errors
                error_history.pop(0)
                
            return error_details
            
        except Exception as log_error:
            print(f"Critical: Failed to log error: {log_error}")
            return {'error': 'Failed to log error', 'timestamp': datetime.now().isoformat()}
    
    @staticmethod
    def log_response_details(response: str, duration: float, token_count: int, session_id: str = None) -> Dict:
        """Log detailed response information and return metrics."""
        try:
            tokens_per_second = token_count / duration if duration > 0 else 0
            
            response_metrics = {
                'timestamp': datetime.now().isoformat(),
                'session_id': session_id,
                'duration': duration,
                'token_count': token_count,
                'response_length': len(response),
                'tokens_per_second': tokens_per_second,
                'response_preview': response[:150] + ('...' if len(response) > 150 else '')
            }
            
            logger.info(f"📤 RESPONSE GENERATED:")
            logger.info(f"   Session: {session_id}")
            logger.info(f"   Duration: {duration:.2f} seconds")
            logger.info(f"   Token Count: ~{token_count} tokens")
            logger.info(f"   Response Length: {len(response)} characters")
            logger.info(f"   Tokens/Second: {tokens_per_second:.2f}")
            logger.info(f"   Response Preview: {response_metrics['response_preview']}")
            
            # Store in performance history
            performance_history.append(response_metrics)
            if len(performance_history) > 200:  # Keep last 200 entries
                performance_history.pop(0)
                
            return response_metrics
            
        except Exception as e:
            logger.error(f"Failed to log response details: {e}")
            return {'error': str(e), 'timestamp': datetime.now().isoformat()}


@asynccontextmanager
async def error_handler(context: str, session_id: str = None):
    """Context manager for comprehensive error handling."""
    try:
        yield
    except Exception as e:
        VerboseLogger.log_error(e, context, session_id)
        raise

async def get_system_status() -> Dict:
    """Get comprehensive system status for interactive display."""
    async with error_handler("get_system_status"):
        try:
            # Get system metrics
            system_metrics = VerboseLogger.log_system_info()
            
            # Test Ollama connectivity with better error handling
            ollama_status = "❌ Unknown"
            try:
                client = ollama.AsyncClient(host=config.ollama.host)
                models = await asyncio.wait_for(client.list(), timeout=5.0)
                ollama_status = "✅ Connected"
                available_models = [model.get('name', 'Unknown') for model in models.get('models', [])]
            except asyncio.TimeoutError:
                ollama_status = "⚠️ Timeout"
                available_models = []
            except Exception as e:
                ollama_status = f"❌ Error: {str(e)[:50]}"
                available_models = []
            
            # Calculate performance metrics
            avg_response_time = 0
            total_tokens = 0
            if performance_history:
                recent_perf = performance_history[-10:]  # Last 10 responses
                avg_response_time = sum(p.get('duration', 0) for p in recent_perf) / len(recent_perf)
                total_tokens = sum(p.get('token_count', 0) for p in performance_history)
            
            status = {
                "timestamp": datetime.now().isoformat(),
                "cpu_usage": f"{system_metrics.get('cpu_percent', 0):.1f}%",
                "memory_usage": f"{system_metrics.get('memory_percent', 0):.1f}%",
                "memory_available": f"{system_metrics.get('memory_used_gb', 0):.1f}GB",
                "active_sessions": len(active_sessions),
                "ollama_status": ollama_status,
                "model": config.ollama.model_name,
                "max_tokens": config.model.num_predict,
                "available_models": available_models,
                "avg_response_time": f"{avg_response_time:.2f}s",
                "total_tokens_generated": total_tokens,
                "total_requests": len(performance_history),
                "error_count": len(error_history),
                "uptime": max(0, time.time() - min((session.get('start_time', time.time()) for session in active_sessions.values()), default=time.time())) if active_sessions else 0.0
            }
            
            return status
            
        except Exception as e:
            VerboseLogger.log_error(e, "get_system_status")
            return {
                "error": "System status unavailable",
                "error_message": str(e),
                "timestamp": datetime.now().isoformat()
            }


async def get_enhanced_ollama_response(user_message: str, session_id: str, message_obj: cl.Message) -> str:
    """Get comprehensive response from Ollama with real-time updates and verbose logging."""
    start_time = time.time()
    full_response = ""
    token_count = 0
    
    try:
        # Log request details with metrics
        request_metrics = VerboseLogger.log_request_details(user_message, session_id)
        
        # Update message with processing status
        await message_obj.stream_token("🤖 **Processing your request...**\n\n")
        
        # Initialize client with verbose logging
        logger.info(f"🔗 Connecting to Ollama at {config.ollama.host}")
        client = ollama.AsyncClient(host=config.ollama.host)
        
        # Prepare messages with context awareness
        messages = [
            {"role": "system", "content": config.model.system_prompt},
            {"role": "user", "content": user_message}
        ]
        
        # Log model configuration
        logger.info(f"🎯 MODEL CONFIG:")
        logger.info(f"   Model: {config.ollama.model_name}")
        logger.info(f"   Max Tokens: {config.model.num_predict}")
        logger.info(f"   Temperature: {config.model.temperature}")
        logger.info(f"   Top-P: {config.model.top_p}")
        
        # Start streaming with real-time feedback
        await message_obj.stream_token("🔄 **Generating response...**\n\n")
        
        response_start_time = time.time()
        chunk_count = 0
        
        # Stream response with verbose logging
        async for chunk in await client.chat(
            model=config.ollama.model_name,
            messages=messages,
            stream=True,
            options=config.get_ollama_options()
        ):
            content = chunk["message"]["content"]
            if content:
                full_response += content
                token_count += len(content.split())
                chunk_count += 1
                
                # Stream to user
                await message_obj.stream_token(content)
                
                # Log streaming progress every 10 chunks
                if chunk_count % 10 == 0:
                    current_time = time.time() - response_start_time
                    logger.debug(f"🟢 Streaming: {chunk_count} chunks, {token_count} tokens, {current_time:.1f}s")
        
        # Calculate final metrics
        total_duration = time.time() - start_time
        response_duration = time.time() - response_start_time
        
        # Log comprehensive response details with metrics
        response_metrics = VerboseLogger.log_response_details(full_response, total_duration, token_count, session_id)
        
        # Update session metrics
        if session_id in active_sessions:
            active_sessions[session_id]['total_requests'] += 1
            active_sessions[session_id]['total_tokens'] += token_count
            active_sessions[session_id]['last_request_time'] = datetime.now().isoformat()
        
        # Store performance metrics
        performance_metrics.append({
            "timestamp": datetime.now().isoformat(),
            "session_id": session_id,
            "input_length": len(user_message),
            "output_length": len(full_response),
            "token_count": token_count,
            "total_duration": total_duration,
            "response_duration": response_duration,
            "tokens_per_second": token_count / response_duration if response_duration > 0 else 0
        })
        
        # Keep only last 100 metrics
        if len(performance_metrics) > 100:
            performance_metrics.pop(0)
        
        logger.info(f"✅ RESPONSE COMPLETED: {total_duration:.2f}s total, {token_count} tokens")
        return full_response.strip()
    
    except Exception as e:
        error_duration = time.time() - start_time
        
        # Log detailed error information
        error_details = VerboseLogger.log_error(e, "get_enhanced_ollama_response", session_id)
        
        # Create user-friendly error message
        if "connection" in str(e).lower():
            error_response = f"🔌 **Connection Issue**\n\nI'm having trouble connecting to the AI model. Please check that Ollama is running and try again.\n\n*Error occurred after {error_duration:.2f}s*"
        elif "timeout" in str(e).lower():
            error_response = f"⏰ **Request Timeout**\n\nThe request took too long to process. Try asking a simpler question or check system performance.\n\n*Timeout after {error_duration:.2f}s*"
        elif "model" in str(e).lower():
            error_response = f"🤖 **Model Issue**\n\nThere's an issue with the AI model '{config.ollama.model_name}'. Please verify the model is available.\n\n*Error: {str(e)[:100]}*"
        else:
            error_response = f"⚠️ **Processing Error**\n\nI encountered an unexpected error while processing your request.\n\n*Error Type: {type(e).__name__}*\n*Duration: {error_duration:.2f}s*\n\nPlease try again or use `/help` for assistance."
        
        await message_obj.stream_token(error_response)
        return error_response


@cl.on_chat_start
async def start():
    """Initialize chat session with comprehensive system information and interactive features."""
    start_time = time.time()
    session_id = f"session_{len(active_sessions) + 1}_{int(time.time())}"
    
    try:
        # Log system startup
        logger.info(f"🚀 INITIALIZING NEW CHAT SESSION: {session_id}")
        VerboseLogger.log_system_info()
        
        # Get comprehensive system status
        system_status = await get_system_status()
        
        # Create detailed session information
        session_info = {
            'session_id': session_id,
            'start_time': time.time(),  # Store as timestamp for calculations
            'start_time_iso': datetime.now().isoformat(),  # Store as ISO string for display
            'total_requests': 0,
            'total_tokens': 0,
            'last_request_time': None,
            'client_info': {
                'user_agent': getattr(cl.context.session, 'headers', {}).get('user-agent', 'Unknown'),
                'session_id': cl.context.session.id
            }
        }
        
        active_sessions[cl.context.session.id] = session_info
        
        # Send welcome message in the main chat
        welcome_message = f"""Welcome to the **Enhanced AI Chat Assistant**! 🎉

I'm your intelligent AI companion powered by **Llama 3.2 3B** with enhanced features:

✨ **Available Features:**
- 🌙 **Dark/Light Theme Toggle** (top-right corner)  
- 📊 **Real-time Performance Monitoring**
- 💬 **Comprehensive AI Responses** (up to 2048 tokens)
- 🛠️ **Interactive System Commands**
- 📱 **Mobile-Responsive Design**

🚀 **Quick Start:**
- Ask me any question for detailed explanations
- Use commands like `/status`, `/metrics`, or `/help`
- Toggle themes and explore interactive features

*Session {session_id} initialized successfully!*"""
        
        await cl.Message(content=welcome_message).send()
        
        # Log successful initialization
        init_duration = time.time() - start_time
        logger.info(f"✅ CHAT SESSION INITIALIZED: {session_id} in {init_duration:.2f}s")
        logger.info(f"   Total Active Sessions: {len(active_sessions)}")
        logger.info(f"   System Status: {json.dumps(system_status, indent=2)}")
    
    except Exception as e:
        logger.error(f"❌ CHAT INITIALIZATION FAILED: {str(e)}")
        logger.error(f"   Error Type: {type(e).__name__}")
        logger.error(f"   Duration: {time.time() - start_time:.2f}s")
        
        error_message = f"""⚠️ **Initialization Error**

Failed to initialize chat session: {str(e)}

Please refresh the page and try again. Check the logs for detailed error information."""
        
        await cl.Message(content=error_message).send()


@cl.on_message
async def on_message(message: cl.Message):
    """Handle user messages with comprehensive processing, verbose logging, and interactive features."""
    start_time = time.time()
    session_id = None
    
    try:
        # Get session information
        chainlit_session_id = cl.context.session.id
        if chainlit_session_id not in active_sessions:
            logger.warning(f"⚠️ Session not found, creating new session: {chainlit_session_id}")
            session_id = f"session_{len(active_sessions) + 1}_{int(time.time())}"
            active_sessions[chainlit_session_id] = {
                'session_id': session_id,
                'start_time': time.time(),
                'start_time_iso': datetime.now().isoformat(),
                'total_requests': 0,
                'total_tokens': 0
            }
        else:
            session_id = active_sessions[chainlit_session_id]['session_id']
        
        # Enhanced input validation with verbose logging
        user_input = message.content.strip()
        
        # Handle special commands
        if user_input.lower() == '/status':
            await handle_status_command(session_id)
            return
        elif user_input.lower() == '/metrics':
            await handle_metrics_command()
            return
        elif user_input.lower() == '/help':
            await handle_help_command()
            return
        
        # Validate input with detailed logging
        if not user_input:
            logger.warning(f"⚠️ Empty input received from session {session_id}")
            await cl.Message(content="⚠️ Please enter a message to continue our conversation.").send()
            return
            
        if len(user_input) > config.app.max_message_length:
            logger.warning(f"⚠️ Input too long: {len(user_input)} chars (max: {config.app.max_message_length})")
            await cl.Message(
                content=f"⚠️ **Message too long!**\n\nYour message is {len(user_input)} characters. Please keep it under {config.app.max_message_length} characters for optimal processing."
            ).send()
            return
        
        # Log request start
        logger.info(f"📨 MESSAGE RECEIVED: Session {session_id}")
        logger.info(f"   Input length: {len(user_input)} characters")
        logger.info(f"   Word count: {len(user_input.split())} words")
        
        # Determine response type for optimization
        is_simple_greeting = user_input.lower().strip() in ['hi', 'hello', 'hey', 'good morning', 'good afternoon', 'good evening']
        is_simple_question = len(user_input.split()) <= 5 and '?' in user_input
        
        logger.info(f"   Request type: {'Simple greeting' if is_simple_greeting else 'Simple question' if is_simple_question else 'Complex query'}")
        
        # Create response message with initial status
        response_msg = cl.Message(content="")
        await response_msg.send()
        
        # Add interactive typing indicator
        await response_msg.stream_token("🤖 **AI is thinking...**\n\n")
        
        # Process with enhanced Ollama response
        try:
            response_content = await get_enhanced_ollama_response(user_input, session_id, response_msg)
            
            # Finalize response with metadata
            processing_time = time.time() - start_time
            
            # Add response metadata footer
            metadata_footer = f"\n\n---\n📈 *Processed in {processing_time:.2f}s | Session: {session_id}*"
            final_content = response_content + metadata_footer
            
            response_msg.content = final_content
            await response_msg.update()
            
            # Log successful completion
            logger.info(f"✅ MESSAGE COMPLETED: Session {session_id} in {processing_time:.2f}s")
            
        except Exception as response_error:
            error_time = time.time() - start_time
            logger.error(f"❌ RESPONSE ERROR after {error_time:.2f}s: {str(response_error)}")
            
            error_content = f"⚠️ **Response Generation Failed**\n\nError: {str(response_error)}\n\nDuration: {error_time:.2f}s\nSession: {session_id}\n\nPlease try again or contact support if the issue persists."
            response_msg.content = error_content
            await response_msg.update()
    
    except Exception as e:
        total_error_time = time.time() - start_time
        logger.error(f"❌ CRITICAL MESSAGE HANDLING ERROR after {total_error_time:.2f}s: {str(e)}")
        logger.error(f"   Error Type: {type(e).__name__}")
        logger.error(f"   Session: {session_id or 'Unknown'}")
        
        try:
            await cl.Message(
                content=f"❌ **Critical Error**\n\nA critical error occurred while processing your message: {str(e)}\n\nDuration: {total_error_time:.2f}s\n\nPlease refresh the page and try again."
            ).send()
        except:
            logger.error(f"❌ Failed to send error message to user")


async def handle_status_command(session_id: str):
    """Handle /status command with comprehensive system information."""
    try:
        system_status = await get_system_status()
        session_info = active_sessions.get(cl.context.session.id, {})
        
        # Get additional analytics
        performance_summary = get_performance_summary()
        error_summary = get_error_summary()
        
        status_content = f"""📈 **Enhanced System Status Report**

🔋 **System Metrics**
- CPU Usage: {system_status.get('cpu_usage', 'N/A')}
- Memory Usage: {system_status.get('memory_usage', 'N/A')}
- Memory Available: {system_status.get('memory_available', 'N/A')}
- Ollama Status: {system_status.get('ollama_status', 'Unknown')}
- System Uptime: {format_uptime(system_status.get('uptime', 0))}

📋 **Session Information**
- Session ID: `{session_id}`
- Total Requests: {session_info.get('total_requests', 0)}
- Total Tokens: {session_info.get('total_tokens', 0)}
- Active Sessions: {len(active_sessions)}
- Average Response Time: {system_status.get('avg_response_time', 'N/A')}

🤖 **Model Configuration**
- Model: {system_status.get('model', 'Unknown')}
- Available Models: {', '.join(system_status.get('available_models', ['None']))[:100]}
- Max Tokens: {system_status.get('max_tokens', 'Unknown')}
- Temperature: {config.model.temperature}
- Top-P: {config.model.top_p}

📊 **Performance Summary**
- Total Requests Processed: {system_status.get('total_requests', 0)}
- Total Tokens Generated: {system_status.get('total_tokens_generated', 0)}
- Error Count: {system_status.get('error_count', 0)}
- Success Rate: {performance_summary.get('success_rate', 'N/A')}%

💡 **Available Commands**
- `/status` - Show this enhanced status report
- `/metrics` - Show detailed performance analytics
- `/help` - Show comprehensive help information
- Toggle theme with the button in top-right corner"""
        
        await cl.Message(content=status_content).send()
        logger.info(f"📈 Enhanced status command executed for session {session_id}")
        
    except Exception as e:
        VerboseLogger.log_error(e, "handle_status_command", session_id)
        await cl.Message(content=f"⚠️ **Status Command Failed**\n\nUnable to retrieve system status: {str(e)}\n\nPlease try again or check system logs for details.").send()


async def handle_metrics_command():
    """Handle /metrics command with enhanced performance analytics."""
    try:
        if not performance_history and not performance_metrics:
            await cl.Message(content="📈 **No performance metrics available yet.**\n\nStart a conversation to generate metrics!").send()
            return
        
        # Use enhanced performance history if available, fallback to old metrics
        metrics_data = performance_history if performance_history else performance_metrics
        
        # Calculate comprehensive statistics
        recent_metrics = metrics_data[-10:]  # Last 10 requests
        if not recent_metrics:
            await cl.Message(content="📈 **Insufficient metrics data.**\n\nNeed at least one completed request to show metrics.").send()
            return
            
        # Calculate averages safely
        avg_duration = sum(m.get('duration', m.get('total_duration', 0)) for m in recent_metrics) / len(recent_metrics)
        avg_tokens = sum(m.get('token_count', 0) for m in recent_metrics) / len(recent_metrics)
        avg_tokens_per_sec = sum(m.get('tokens_per_second', 0) for m in recent_metrics) / len(recent_metrics)
        
        # Get performance and error summaries
        performance_summary = get_performance_summary()
        error_summary = get_error_summary()
        
        metrics_content = f"""📈 **Enhanced Performance Metrics Dashboard**

🔥 **Recent Performance (Last {len(recent_metrics)} requests)**
- Average Response Time: {avg_duration:.2f}s
- Average Tokens Generated: {avg_tokens:.0f}
- Average Tokens/Second: {avg_tokens_per_sec:.1f}
- Success Rate: {performance_summary.get('success_rate', 0):.1f}%

📋 **Overall Statistics**
- Total Requests Processed: {len(metrics_data)}
- Successful Requests: {performance_summary.get('successful_requests', 0)}
- Active Sessions: {len(active_sessions)}
- Metrics Stored: {len(metrics_data)}/200

⚠️ **Error Analysis**
- Total Errors: {error_summary.get('total_errors', 0)}
- Recent Errors (1h): {error_summary.get('recent_errors', 0)}
- Most Common Error: {error_summary.get('most_common_error', 'None')}

🎯 **Performance Trends**
- Best Response Time: {min((m.get('duration', m.get('total_duration', float('inf'))) for m in metrics_data), default=0):.2f}s
- Worst Response Time: {max((m.get('duration', m.get('total_duration', 0)) for m in metrics_data), default=0):.2f}s
- Total Tokens Generated: {sum(m.get('token_count', 0) for m in metrics_data)}

🔍 **Latest Request Details**
"""
        
        if recent_metrics:
            latest = recent_metrics[-1]
            duration_key = 'duration' if 'duration' in latest else 'total_duration'
            metrics_content += f"""
- Duration: {latest.get(duration_key, 0):.2f}s
- Tokens: {latest.get('token_count', 0)}
- Input Length: {latest.get('input_length', 0)} chars
- Output Length: {latest.get('output_length', latest.get('response_length', 0))} chars
- Tokens/Second: {latest.get('tokens_per_second', 0):.1f}
- Timestamp: {latest.get('timestamp', 'Unknown')}
- Session: {latest.get('session_id', 'Unknown')}"""
        
        await cl.Message(content=metrics_content).send()
        logger.info(f"📈 Enhanced metrics command executed - {len(metrics_data)} metrics available")
        
    except Exception as e:
        VerboseLogger.log_error(e, "handle_metrics_command")
        await cl.Message(content=f"⚠️ **Metrics Command Failed**\n\nUnable to retrieve performance metrics: {str(e)}\n\nThis might indicate a system issue. Please try again or check logs.").send()


async def handle_help_command():
    """Handle /help command with comprehensive usage information."""
    help_content = f"""🎆 **Comprehensive AI Chat Agent - Help Guide**

🔧 **Available Commands**
- `/status` - Show system status and session information
- `/metrics` - Display performance metrics and analytics
- `/help` - Show this help guide

💬 **Conversation Features**
- **Comprehensive Responses**: Ask detailed questions for in-depth explanations
- **Real-time Streaming**: Watch responses generate in real-time
- **Verbose Logging**: All interactions are logged with detailed metrics
- **Performance Tracking**: Response times and token counts are monitored

💡 **Tips for Best Results**
- Use specific, detailed questions for comprehensive explanations
- Simple greetings will get brief, friendly responses
- All processing is done locally for privacy
- Check `/status` for system performance information
- Use `/metrics` to see conversation analytics

⚙️ **Current Configuration**
- Model: {config.ollama.model_name}
- Max Tokens: {config.model.num_predict}
- Temperature: {config.model.temperature}
- Timeout: {config.ollama.timeout}s

🔒 **Privacy & Security**
- All conversations remain on your local machine
- No data is sent to external services
- Session information is temporary and local

**Ready to chat!** Ask me anything for detailed, comprehensive responses."""
    
    await cl.Message(content=help_content).send()
    logger.info(f"🎆 Help command executed")


@cl.on_chat_end
async def on_chat_end():
    """Enhanced chat session cleanup with comprehensive logging and metrics."""
    cleanup_start_time = time.time()
    
    try:
        chainlit_session_id = cl.context.session.id
        
        if chainlit_session_id in active_sessions:
            session_info = active_sessions[chainlit_session_id]
            session_id = session_info.get('session_id', 'Unknown')
            
            # Calculate session statistics
            start_time_iso = session_info.get('start_time_iso', datetime.now().isoformat())
            try:
                start_time = datetime.fromisoformat(start_time_iso)
            except (ValueError, TypeError):
                # Fallback if start_time_iso is not available
                start_time = datetime.now()
            
            session_duration = (datetime.now() - start_time).total_seconds()
            
            # Log comprehensive session summary
            logger.info(f"📊 SESSION SUMMARY: {session_id}")
            logger.info(f"   Duration: {session_duration:.2f} seconds ({session_duration/60:.1f} minutes)")
            logger.info(f"   Total Requests: {session_info.get('total_requests', 0)}")
            logger.info(f"   Total Tokens: {session_info.get('total_tokens', 0)}")
            logger.info(f"   Last Request: {session_info.get('last_request_time', 'None')}")
            
            if session_info.get('total_requests', 0) > 0:
                avg_tokens_per_request = session_info.get('total_tokens', 0) / session_info.get('total_requests', 1)
                logger.info(f"   Average Tokens/Request: {avg_tokens_per_request:.1f}")
            
            # Remove session from active sessions
            del active_sessions[chainlit_session_id]
            
            logger.info(f"✅ SESSION ENDED: {session_id}")
            logger.info(f"   Remaining Active Sessions: {len(active_sessions)}")
        else:
            logger.warning(f"⚠️ Session cleanup attempted for unknown session: {chainlit_session_id}")
        
        # Log cleanup performance
        cleanup_duration = time.time() - cleanup_start_time
        logger.info(f"🧹 Session cleanup completed in {cleanup_duration:.3f}s")
        
        # Log current system status
        VerboseLogger.log_system_info()
    
    except Exception as e:
        cleanup_duration = time.time() - cleanup_start_time
        logger.error(f"❌ SESSION CLEANUP ERROR after {cleanup_duration:.3f}s: {str(e)}")
        logger.error(f"   Error Type: {type(e).__name__}")
        logger.error(f"   Session ID: {chainlit_session_id if 'chainlit_session_id' in locals() else 'Unknown'}")


if __name__ == "__main__":
    # Enhanced startup logging with comprehensive system information
    logger.info("\n" + "="*80)
    logger.info("🚀 COMPREHENSIVE AI CHAT AGENT STARTING UP")
    logger.info("="*80)
    
    # Log configuration details
    logger.info(f"🔧 CONFIGURATION:")
    logger.info(f"   Model: {config.ollama.model_name}")
    logger.info(f"   Host: {config.ollama.host}")
    logger.info(f"   Max Tokens: {config.model.num_predict}")
    logger.info(f"   Temperature: {config.model.temperature}")
    logger.info(f"   Top-P: {config.model.top_p}")
    logger.info(f"   Timeout: {config.ollama.timeout}s")
    logger.info(f"   Max Message Length: {config.app.max_message_length}")
    logger.info(f"   Log Level: {config.app.log_level}")
    
    # Log system information
    try:
        VerboseLogger.log_system_info()
    except Exception as e:
        logger.warning(f"⚠️ Could not get system info: {e}")
    
    # Log feature status
    logger.info(f"🎆 FEATURES ENABLED:")
    logger.info(f"   ✅ Comprehensive Responses (up to {config.model.num_predict} tokens)")
    logger.info(f"   ✅ Verbose Logging with Performance Metrics")
    logger.info(f"   ✅ Interactive Commands (/status, /metrics, /help)")
    logger.info(f"   ✅ Real-time Streaming Responses")
    logger.info(f"   ✅ Session Management and Analytics")
    logger.info(f"   ✅ System Status Monitoring")
    
    logger.info("\n✅ COMPREHENSIVE AI CHAT AGENT READY!")
    logger.info("="*80 + "\n")
