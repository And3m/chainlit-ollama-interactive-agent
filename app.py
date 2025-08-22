import asyncio
import time
import logging
import json
import psutil
from datetime import datetime
from typing import Dict, List, Optional
import chainlit as cl
import ollama

# Import configuration
from config import config

# Enhanced logging setup
logging.basicConfig(
    level=getattr(logging, config.app.log_level),
    format='%(asctime)s - %(name)s - %(levelname)s - [%(funcName)s:%(lineno)d] - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('chat_agent.log', encoding='utf-8')
    ]
)
logger = logging.getLogger(__name__)

# Enhanced session tracking with verbose information
active_sessions: Dict[str, Dict] = {}
performance_metrics: List[Dict] = []


class VerboseLogger:
    """Enhanced verbose logging utility."""
    
    @staticmethod
    def log_system_info():
        """Log comprehensive system information."""
        cpu_percent = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        
        logger.info(f"🖥️  SYSTEM STATUS:")
        logger.info(f"   CPU Usage: {cpu_percent}%")
        logger.info(f"   Memory: {memory.percent}% ({memory.used / 1024**3:.1f}GB / {memory.total / 1024**3:.1f}GB)")
        logger.info(f"   Disk Usage: {disk.percent}% ({disk.used / 1024**3:.1f}GB / {disk.total / 1024**3:.1f}GB)")
    
    @staticmethod
    def log_request_details(user_input: str, session_id: str):
        """Log detailed request information."""
        logger.info(f"📥 NEW REQUEST:")
        logger.info(f"   Session: {session_id}")
        logger.info(f"   Input Length: {len(user_input)} characters")
        logger.info(f"   Input Preview: {user_input[:100]}{'...' if len(user_input) > 100 else ''}")
        logger.info(f"   Timestamp: {datetime.now().isoformat()}")
    
    @staticmethod
    def log_response_details(response: str, duration: float, token_count: int):
        """Log detailed response information."""
        logger.info(f"📤 RESPONSE GENERATED:")
        logger.info(f"   Duration: {duration:.2f} seconds")
        logger.info(f"   Token Count: ~{token_count} tokens")
        logger.info(f"   Response Length: {len(response)} characters")
        logger.info(f"   Tokens/Second: {token_count/duration:.2f}")
        logger.info(f"   Response Preview: {response[:150]}{'...' if len(response) > 150 else ''}")


async def get_system_status() -> Dict:
    """Get comprehensive system status for interactive display."""
    try:
        cpu_percent = psutil.cpu_percent(interval=0.1)
        memory = psutil.virtual_memory()
        
        # Test Ollama connectivity
        try:
            client = ollama.AsyncClient(host=config.ollama.host)
            await asyncio.wait_for(client.list(), timeout=5.0)
            ollama_status = "✅ Connected"
        except Exception:
            ollama_status = "❌ Disconnected"
        
        return {
            "cpu_usage": f"{cpu_percent:.1f}%",
            "memory_usage": f"{memory.percent:.1f}%",
            "memory_available": f"{memory.available / 1024**3:.1f}GB",
            "active_sessions": len(active_sessions),
            "ollama_status": ollama_status,
            "model": config.ollama.model_name,
            "max_tokens": config.model.num_predict
        }
    except Exception as e:
        logger.error(f"Failed to get system status: {e}")
        return {"error": "System status unavailable"}


async def get_enhanced_ollama_response(user_message: str, session_id: str, message_obj: cl.Message) -> str:
    """Get comprehensive response from Ollama with real-time updates and verbose logging."""
    start_time = time.time()
    full_response = ""
    token_count = 0
    
    try:
        # Log request details
        VerboseLogger.log_request_details(user_message, session_id)
        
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
        
        # Log comprehensive response details
        VerboseLogger.log_response_details(full_response, total_duration, token_count)
        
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
        logger.error(f"❌ OLLAMA ERROR after {error_duration:.2f}s: {str(e)}")
        logger.error(f"   Error Type: {type(e).__name__}")
        logger.error(f"   Session: {session_id}")
        
        error_response = f"⚠️ I encountered an error while processing your request: {str(e)}\n\nPlease try again or check the system logs for details."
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
            'start_time': datetime.now().isoformat(),
            'total_requests': 0,
            'total_tokens': 0,
            'last_request_time': None,
            'client_info': {
                'user_agent': getattr(cl.context.session, 'headers', {}).get('user-agent', 'Unknown'),
                'session_id': cl.context.session.id
            }
        }
        
        active_sessions[cl.context.session.id] = session_info
        
        # Create simplified welcome message with system status
        welcome_content = f"""🚀 **AI Chat Agent - Ready!**

🔋 **System Status**
- **Model**: `{system_status.get('model', 'Unknown')}`
- **Max Tokens**: {system_status.get('max_tokens', 'Unknown')}
- **Ollama**: {system_status.get('ollama_status', 'Unknown')}
- **Session**: `{session_id}`

💡 **Quick Commands**
- Type `/status` for system info
- Type `/metrics` for performance data
- Type `/help` for feature guide

**Ready for conversation!** Ask me anything.

*Developed by [Vijay Andem](https://github.com/And3m) | Enhanced Interactive Chat Agent*"""
        
        await cl.Message(content=welcome_content).send()
        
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
                'start_time': datetime.now().isoformat(),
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
        
        status_content = f"""📈 **System Status Report**

🔋 **System Metrics**
- CPU Usage: {system_status.get('cpu_usage', 'N/A')}
- Memory Usage: {system_status.get('memory_usage', 'N/A')}
- Memory Available: {system_status.get('memory_available', 'N/A')}
- Ollama Status: {system_status.get('ollama_status', 'Unknown')}

📋 **Session Information**
- Session ID: `{session_id}`
- Total Requests: {session_info.get('total_requests', 0)}
- Total Tokens: {session_info.get('total_tokens', 0)}
- Active Sessions: {len(active_sessions)}

🤖 **Model Configuration**
- Model: {system_status.get('model', 'Unknown')}
- Max Tokens: {system_status.get('max_tokens', 'Unknown')}
- Temperature: {config.model.temperature}
- Top-P: {config.model.top_p}

💡 **Available Commands**
- `/status` - Show this status report
- `/metrics` - Show performance metrics
- `/help` - Show help information"""
        
        await cl.Message(content=status_content).send()
        logger.info(f"📈 Status command executed for session {session_id}")
        
    except Exception as e:
        logger.error(f"Status command failed: {e}")
        await cl.Message(content=f"⚠️ Failed to get status: {str(e)}").send()


async def handle_metrics_command():
    """Handle /metrics command with performance analytics."""
    try:
        if not performance_metrics:
            await cl.Message(content="📈 **No performance metrics available yet.**\n\nStart a conversation to generate metrics!").send()
            return
        
        # Calculate statistics
        recent_metrics = performance_metrics[-10:]  # Last 10 requests
        avg_duration = sum(m['total_duration'] for m in recent_metrics) / len(recent_metrics)
        avg_tokens = sum(m['token_count'] for m in recent_metrics) / len(recent_metrics)
        avg_tokens_per_sec = sum(m['tokens_per_second'] for m in recent_metrics) / len(recent_metrics)
        
        metrics_content = f"""📈 **Performance Metrics Dashboard**

🔥 **Recent Performance (Last {len(recent_metrics)} requests)**
- Average Response Time: {avg_duration:.2f}s
- Average Tokens Generated: {avg_tokens:.0f}
- Average Tokens/Second: {avg_tokens_per_sec:.1f}

📋 **Session Statistics**
- Total Requests Processed: {len(performance_metrics)}
- Active Sessions: {len(active_sessions)}
- Metrics Stored: {len(performance_metrics)}/100

🔍 **Latest Request Details**
"""
        
        if recent_metrics:
            latest = recent_metrics[-1]
            metrics_content += f"""
- Duration: {latest['total_duration']:.2f}s
- Tokens: {latest['token_count']}
- Input Length: {latest['input_length']} chars
- Output Length: {latest['output_length']} chars
- Timestamp: {latest['timestamp']}"""
        
        await cl.Message(content=metrics_content).send()
        logger.info(f"📈 Metrics command executed - {len(performance_metrics)} metrics available")
        
    except Exception as e:
        logger.error(f"Metrics command failed: {e}")
        await cl.Message(content=f"⚠️ Failed to get metrics: {str(e)}").send()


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
            start_time = datetime.fromisoformat(session_info.get('start_time', datetime.now().isoformat()))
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
