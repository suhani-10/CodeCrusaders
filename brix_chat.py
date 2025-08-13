import os
import time
import pickle
import requests
import pandas as pd
import streamlit as st
from bs4 import BeautifulSoup

# Load configuration
try:
    from config_loader import get_config
except ImportError:
    def get_config(key, default=None):
        return os.getenv(key, default)

# Load Material Design theme
try:
    from ui_theme import apply_material_theme, create_material_header, create_material_card, create_chat_message, create_feature_grid
    from enhanced_components import material_button, material_metric, material_progress, material_alert
    THEME_LOADED = True
except ImportError:
    THEME_LOADED = False

try:
    from langchain_ollama import OllamaLLM
except ImportError:
    from langchain.llms import Ollama as OllamaLLM

from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain_community.document_loaders import TextLoader, CSVLoader, PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains.summarize import load_summarize_chain

# --- Telegram Config (Load from environment or config) ---
BOT_TOKEN = get_config("TELEGRAM_BOT_TOKEN", "7947839669:AAHt9JCcqGIEzmKPvQihKAzvsc8t_7-_W2Q")
CHAT_ID = get_config("TELEGRAM_CHAT_ID", "-4871810861")

# --- Memory Persistence ---
MEMORY_FILE = "memory.pkl"

def load_memory_from_file():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "rb") as f:
            return pickle.load(f)
    return ConversationBufferMemory()

def save_memory_to_file(mem):
    with open(MEMORY_FILE, "wb") as f:
        pickle.dump(mem, f)

if "memory" not in st.session_state:
    st.session_state.memory = load_memory_from_file()

memory = st.session_state.memory

# --- Telegram Message Function ---
def send_telegram_message(message):
    if not BOT_TOKEN or not CHAT_ID:
        st.warning("⚠️ Telegram credentials not configured. Set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID environment variables.")
        return False
    
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": message}
    try:
        res = requests.post(url, json=data, timeout=10)
        return res.status_code == 200
    except Exception as e:
        st.error(f"Failed to send Telegram message: {e}")
        return False

# --- BRIX Personality ---
system_prompt = (
    "You are BRIX, an AI assistant created by Chandan Kumar, co-founder of Bluerope. "
    "You are helpful, smart, and professional. Be friendly but efficient."
)

# --- LangChain + Ollama Setup ---
try:
    ollama_host = get_config("OLLAMA_HOST", "http://localhost:11434")
    ollama_model = get_config("OLLAMA_MODEL", "mistral:instruct")
    
    llm = OllamaLLM(model=ollama_model, base_url=ollama_host)
    chat_chain = ConversationChain(llm=llm, memory=memory, verbose=False)
except Exception as e:
    st.error(f"❌ Error connecting to Ollama: {e}")
    st.info("Please ensure Ollama is installed and the mistral:instruct model is available.")
    st.info(f"Trying to connect to: {get_config('OLLAMA_HOST', 'http://localhost:11434')}")
    st.stop()

# --- Streamlit UI Setup ---
st.set_page_config(
    page_title="BRIX – Bluerope AI", 
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply Material Design theme
if THEME_LOADED:
    apply_material_theme()
    create_material_header("BRIX", "Bluerope Intelligence Exchange", "🧠")
else:
    st.title("🧠 BRIX – Bluerope AI Agent")

# --- Navigation ---
with st.sidebar:
    st.markdown("### 🧭 Navigation")
    
    if THEME_LOADED:
        # Create feature overview
        features = [
            ("💬", "Chat", "AI Assistant"),
            ("📊", "Analyze", "Spreadsheets"),
            ("📄", "Summarize", "Documents"),
            ("🌐", "Search", "Web Agent"),
            ("📡", "Monitor", "Lead Tracker")
        ]
        create_feature_grid(features)
    
    mode = st.radio("Choose what you want to do:", [
        "💬 Chat with BRIX",
        "📂 Upload & Summarize File",
        "📊 Analyze Spreadsheet",
        "🌐 Web Search Agent",
        "🤖 Create AI Agents",
        "📡 Monitor Google Sheet"
    ])
    
    st.markdown("---")
    st.markdown("**🏢 Bluerope**")
    st.markdown("*Intelligence Exchange*")

# --- Chat with BRIX ---
if mode == "💬 Chat with BRIX":
    if THEME_LOADED:
        create_material_card(
            "Ask BRIX anything! I can help with analysis, research, coding, and more.",
            "💬 Chat Assistant",
            "🤖"
        )
    else:
        st.subheader("💬 Ask BRIX anything")

    col1, col2 = st.columns([3, 1])
    with col2:
        if st.button("🔄 Reset Memory", help="Clear conversation history"):
            st.session_state.memory = ConversationBufferMemory()
            save_memory_to_file(st.session_state.memory)
            if THEME_LOADED:
                material_alert("Memory cleared successfully! 🧹", "success")
            else:
                st.success("Memory cleared! 🧹")

    user_input = st.text_input("💭 Your message:", key="chat_input", placeholder="Ask me anything...")

    if len(memory.chat_memory.messages) == 0:
        memory.chat_memory.add_user_message(system_prompt)

    if user_input:
        if THEME_LOADED:
            create_chat_message(user_input, is_user=True)
        
        with st.spinner("🤔 BRIX is thinking..."):
            response = chat_chain.run(user_input)
            save_memory_to_file(memory)
        
        if THEME_LOADED:
            create_chat_message(response, is_user=False)
        else:
            st.markdown(f"**🤖 BRIX:** {response}")

# --- File Upload & Summarize ---
elif mode == "📂 Upload & Summarize File":
    if THEME_LOADED:
        create_material_card(
            "Upload documents for AI-powered summarization and analysis.",
            "📄 Document Processor",
            "📂"
        )
    else:
        st.subheader("📂 Upload .txt, .csv, or .pdf")
    uploaded_file = st.file_uploader("Upload file", type=["txt", "csv", "pdf"])

    if uploaded_file:
        file_path = os.path.join("temp", uploaded_file.name)
        os.makedirs("temp", exist_ok=True)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getvalue())

        if uploaded_file.name.endswith(".txt"):
            loader = TextLoader(file_path)
        elif uploaded_file.name.endswith(".csv"):
            loader = CSVLoader(file_path)
        elif uploaded_file.name.endswith(".pdf"):
            loader = PyPDFLoader(file_path)
        else:
            st.error("Unsupported format.")
            loader = None

        if loader:
            docs = loader.load()
            splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
            chunks = splitter.split_documents(docs)

            with st.spinner("Summarizing..."):
                summary_chain = load_summarize_chain(llm, chain_type="stuff")
                summary = summary_chain.run(chunks)

            if THEME_LOADED:
                material_alert("Document summarized successfully! ✅", "success")
                create_material_card(summary, "📝 Summary", "✨")
            else:
                st.success("✅ Summary:")
                st.markdown(summary)

            send_telegram_message(f"✅ BRIX summarized your file: {uploaded_file.name}")

# --- Spreadsheet Analyzer ---
elif mode == "📊 Analyze Spreadsheet":
    if THEME_LOADED:
        create_material_card(
            "Connect Google Sheets or upload Excel files for intelligent data analysis.",
            "📊 Data Analyzer",
            "📈"
        )
    else:
        st.subheader("📊 Analyze Google Sheet or Excel")
    sheet_link = st.text_input("Paste Google Sheet link (anyone can view)")
    df = None

    if sheet_link and "docs.google.com" in sheet_link:
        try:
            file_id = sheet_link.split("/d/")[1].split("/")[0]
            export_url = f"https://docs.google.com/spreadsheets/d/{file_id}/export?format=xlsx"
            df = pd.read_excel(export_url)
            if THEME_LOADED:
                material_alert("Google Sheet loaded successfully! ✅", "success")
            else:
                st.success("✅ Google Sheet loaded")
        except Exception as e:
            if THEME_LOADED:
                material_alert(f"Error loading sheet: {e}", "error")
            else:
                st.error(f"❌ Error: {e}")

    uploaded_excel = st.file_uploader("Or upload Excel file", type="xlsx")
    if uploaded_excel:
        try:
            df = pd.read_excel(uploaded_excel)
            if THEME_LOADED:
                material_alert("Excel file uploaded successfully! ✅", "success")
            else:
                st.success("✅ Excel uploaded")
        except Exception as e:
            if THEME_LOADED:
                material_alert(f"Error reading file: {e}", "error")
            else:
                st.error(f"❌ Error reading file: {e}")

    if df is not None:
        st.dataframe(df.head())
        question = st.text_input("Ask something about this data:")
        
        if question:
            with st.spinner("🤔 Analyzing data..."):
                context = f"Data summary: {df.describe().to_string()}\n\nColumns: {list(df.columns)}\n\nQuestion: {question}"
                response = chat_chain.run(context)
                st.markdown(f"**🤖 BRIX:** {response}")

# --- Google Sheets Monitor ---
elif mode == "📡 Monitor Google Sheet":
    st.subheader("📡 Google Sheets Lead Monitor")
    st.success(f"✅ Telegram configured! Bot will send notifications to chat ID: {CHAT_ID}")
    
    col1, col2 = st.columns(2)
    
    with col1:
        sheet_url = st.text_input("📊 Google Sheets URL:", placeholder="https://docs.google.com/spreadsheets/d/...")
        sheet_name = st.text_input("📝 Sheet Name:", value="Leads")
    
    with col2:
        check_interval = st.number_input("⏱️ Check Interval (seconds):", min_value=10, max_value=3600, value=60)
    
    if sheet_url and st.button("🔍 Test Sheet Connection"):
        try:
            file_id = sheet_url.split("/d/")[1].split("/")[0]
            export_url = f"https://docs.google.com/spreadsheets/d/{file_id}/export?format=csv"
            test_df = pd.read_csv(export_url)
            st.success(f"✅ Connection successful! Found {len(test_df)} rows")
            st.dataframe(test_df.head(3))
        except Exception as e:
            st.error(f"❌ Connection failed: {e}")
    
    if st.button("📤 Send Test Notification"):
        test_message = f"🤖 **BRIX Lead Monitor Test**\n\n✅ Your lead monitoring system is working!\n⏰ Time: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}"
        success = send_telegram_message(test_message)
        
        if success:
            st.success("✅ Test notification sent successfully!")
        else:
            st.error("❌ Failed to send test notification")
    
    if sheet_url and st.button("🚀 Start Quick Monitor"):
        try:
            from sheets_monitor import SheetsMonitor
            
            monitor = SheetsMonitor(BOT_TOKEN, CHAT_ID, check_interval)
            new_entries = monitor.check_for_new_entries(sheet_url, sheet_name)
            
            if new_entries:
                for entry in new_entries:
                    lead_message = monitor.generate_lead_message(entry)
                    success = monitor.send_telegram_message(lead_message)
                    
                    if success:
                        st.success(f"✅ Notification sent for: {entry.get('Name', 'Unknown')}")
                    else:
                        st.error(f"❌ Failed to send notification")
                
                st.info(f"📊 Processed {len(new_entries)} entries")
            else:
                st.info("📋 No new entries found. Add a test entry to your sheet and try again.")
                
        except Exception as e:
            st.error(f"❌ Monitor error: {e}")_input("Ask something about this data:")
        
        if question:
            with st.spinner("🤔 Analyzing data..."):
                context = f"Data summary: {df.describe().to_string()}\n\nColumns: {list(df.columns)}\n\nQuestion: {question}"
                response = chat_chain.run(context)
                st.markdown(f"**🤖 BRIX:** {response}")

# --- Google Sheets Monitor ---
elif mode == "📡 Monitor Google Sheet":
    if THEME_LOADED:
        create_material_card(
            "Set up automatic lead notifications from Google Sheets to Telegram.",
            "📡 Lead Monitor",
            "🚀"
        )
    else:
        st.subheader("📡 Google Sheets Lead Monitor")
    
    # Check if Telegram is configured
    if not BOT_TOKEN or not CHAT_ID:
        if THEME_LOADED:
            material_alert("⚠️ Telegram not configured. Please set up your bot first.", "warning")
        else:
            st.warning("⚠️ Telegram credentials not configured.")
        
        st.markdown("### 🤖 Setup Telegram Bot")
        st.markdown("1. Message @BotFather on Telegram")
        st.markdown("2. Create a new bot with `/newbot`")
        st.markdown("3. Get your bot token")
        st.markdown("4. Add credentials to config.env file")
        
        if st.button("🔧 Run Interactive Setup"):
            st.info("Run `python telegram_bot_setup.py` in your terminal for interactive setup.")
    else:
        st.success(f"✅ Telegram configured! Bot will send notifications to chat ID: {CHAT_ID}")
        
        # Monitor configuration
        col1, col2 = st.columns(2)
        
        with col1:
            sheet_url = st.text_input("📊 Google Sheets URL:", placeholder="https://docs.google.com/spreadsheets/d/...")
            sheet_name = st.text_input("📝 Sheet Name:", value="Leads", placeholder="e.g., Leads, Contacts")
        
        with col2:
            check_interval = st.number_input("⏱️ Check Interval (seconds):", min_value=10, max_value=3600, value=60)
            auto_start = st.checkbox("🚀 Auto-start monitoring", value=False)
        
        # Test connection
        if sheet_url and st.button("🔍 Test Sheet Connection"):
            try:
                if "docs.google.com" in sheet_url:
                    file_id = sheet_url.split("/d/")[1].split("/")[0]
                    export_url = f"https://docs.google.com/spreadsheets/d/{file_id}/export?format=csv"
                    test_df = pd.read_csv(export_url)
                    
                    if THEME_LOADED:
                        material_alert(f"✅ Connection successful! Found {len(test_df)} rows with columns: {', '.join(test_df.columns)}", "success")
                    else:
                        st.success(f"✅ Connection successful! Found {len(test_df)} rows")
                    
                    st.dataframe(test_df.head(3))
                else:
                    if THEME_LOADED:
                        material_alert("❌ Please provide a valid Google Sheets URL", "error")
                    else:
                        st.error("❌ Please provide a valid Google Sheets URL")
            except Exception as e:
                if THEME_LOADED:
                    material_alert(f"❌ Connection failed: {e}", "error")
                else:
                    st.error(f"❌ Connection failed: {e}")
        
        # Send test notification
        if st.button("📤 Send Test Notification"):
            test_message = f"🤖 **BRIX Lead Monitor Test**\n\n✅ Your lead monitoring system is working!\n⏰ Time: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}"
            success = send_telegram_message(test_message)
            
            if success:
                if THEME_LOADED:
                    material_alert("✅ Test notification sent successfully!", "success")
                else:
                    st.success("✅ Test notification sent!")
            else:
                if THEME_LOADED:
                    material_alert("❌ Failed to send test notification", "error")
                else:
                    st.error("❌ Failed to send test notification")
        
        # Monitoring controls
        st.markdown("### 🎛️ Monitor Controls")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("▶️ Start Monitoring", disabled=not sheet_url):
                if sheet_url:
                    st.session_state.monitoring = True
                    st.session_state.monitor_config = {
                        'sheet_url': sheet_url,
                        'sheet_name': sheet_name,
                        'check_interval': check_interval
                    }
                    if THEME_LOADED:
                        material_alert("🚀 Monitoring started! Check your terminal for logs.", "info")
                    else:
                        st.info("🚀 Monitoring started!")
        
        with col2:
            if st.button("⏸️ Stop Monitoring"):
                st.session_state.monitoring = False
                if THEME_LOADED:
                    material_alert("⏹️ Monitoring stopped.", "info")
                else:
                    st.info("⏹️ Monitoring stopped.")
        
        with col3:
            if st.button("📊 View Logs"):
                st.info("📋 Check your terminal/console for monitoring logs.")
        
        # Display monitoring status
        if hasattr(st.session_state, 'monitoring') and st.session_state.monitoring:
            config = st.session_state.get('monitor_config', {})
            
            if THEME_LOADED:
                create_material_card(
                    f"**Sheet:** {config.get('sheet_name', 'Unknown')}\n**Interval:** {config.get('check_interval', 60)}s\n**Status:** 🟢 Active",
                    "📡 Monitor Status",
                    "🔄"
                )
            else:
                st.success(f"🔄 Monitoring active for: {config.get('sheet_name', 'Unknown')}")
        
        # Instructions
        with st.expander("📖 Setup Instructions"):
            st.markdown("""
            ### 🚀 Quick Setup Guide
            
            1. **Prepare Google Sheet:**
               - Make sure your sheet is publicly viewable ("Anyone with link can view")
               - Include columns like: Name, Email, Phone, Company, Message
            
            2. **Configure Telegram:**
               - Create a bot with @BotFather
               - Get your bot token and chat ID
               - Add them to your config.env file
            
            3. **Start Monitoring:**
               - Enter your Google Sheets URL
               - Set check interval (recommended: 30-60 seconds)
               - Click "Start Monitoring"
            
            4. **Test Everything:**
               - Add a test entry to your sheet
               - Wait for the notification on Telegram
            
            ### 📋 Expected Sheet Format:
            | Name | Email | Phone | Company | Message |
            |------|-------|-------|---------|----------|
            | John Doe | john@example.com | +1234567890 | ABC Corp | Interested in services |
            """)

# --- Web Search Agent ---
elif mode == "🌐 Web Search Agent":
    if THEME_LOADED:
        create_material_card(
            "Search the web and get AI-powered insights and summaries.",
            "🌐 Web Intelligence",
            "🔍"
        )
    else:
        st.subheader("🌐 Web Search Agent")
    
    search_query = st.text_input("🔍 What would you like to search for?")
    
    if search_query:
        with st.spinner("🌐 Searching the web..."):
            # Simple web search simulation
            search_context = f"Web search query: {search_query}\n\nPlease provide insights and information about this topic."
            response = chat_chain.run(search_context)
            
            if THEME_LOADED:
                create_material_card(response, "🔍 Search Results", "🌐")
            else:
                st.markdown(f"**🌐 Search Results:** {response}")

# --- Create AI Agents ---
elif mode == "🤖 Create AI Agents":
    if THEME_LOADED:
        create_material_card(
            "Create specialized AI agents for specific tasks and workflows.",
            "🤖 Agent Factory",
            "⚡"
        )
    else:
        st.subheader("🤖 Create AI Agents")
    
    agent_type = st.selectbox("Choose agent type:", [
        "📧 Email Assistant",
        "📊 Data Analyst",
        "💼 Sales Agent",
        "🎯 Marketing Agent",
        "🔧 Technical Support"
    ])
    
    agent_name = st.text_input("Agent name:", placeholder="e.g., Sales Bot Pro")
    agent_prompt = st.text_area("Agent instructions:", placeholder="Describe what this agent should do...")
    
    if st.button("🚀 Create Agent") and agent_name and agent_prompt:
        # Save agent configuration
        agent_config = {
            "name": agent_name,
            "type": agent_type,
            "prompt": agent_prompt,
            "created": pd.Timestamp.now().isoformat()
        }
        
        if THEME_LOADED:
            material_alert(f"✅ Agent '{agent_name}' created successfully!", "success")
        else:
            st.success(f"✅ Agent '{agent_name}' created!")
        
        # Test the agent
        test_input = st.text_input(f"Test {agent_name}:")
        if test_input:
            with st.spinner(f"🤖 {agent_name} is working..."):
                agent_context = f"You are {agent_name}, a {agent_type}. {agent_prompt}\n\nUser input: {test_input}"
                response = chat_chain.run(agent_context)
                
                if THEME_LOADED:
                    create_chat_message(response, is_user=False, sender=agent_name)
                else:
                    st.markdown(f"**🤖 {agent_name}:** {response}")   if question:
            table_context = df.head(20).to_string(index=False)
            prompt = f"Here is a table:\n{table_context}\n\nQuestion: {question}\nAnswer:"
            with st.spinner("Thinking..."):
                reply = llm(prompt)
            st.markdown(f"**BRIX:** {reply}")

# --- Web Search Agent ---
elif mode == "🌐 Web Search Agent":
    if THEME_LOADED:
        create_material_card(
            "Let BRIX search the web and provide intelligent summaries of findings.",
            "🌐 Web Intelligence",
            "🔍"
        )
    else:
        st.subheader("🌐 Ask BRIX to search the internet")
    search_query = st.text_input("Search for:")

    def search_web(query):
        url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        headers = {"User-Agent": "Mozilla/5.0"}
        try:
            res = requests.get(url, headers=headers, timeout=5)
            soup = BeautifulSoup(res.text, "html.parser")
            results = soup.find_all("div", class_="BNeawe s3v9rd AP7Wnd")
            texts = [r.get_text() for r in results if r.get_text().strip() != ""]
            return "\n".join(texts[:5])
        except Exception as e:
            return f"Error: {e}"

    if search_query:
        with st.spinner("Searching..."):
            result_text = search_web(search_query)

        prompt = f"Search Results:\n{result_text}\n\nUser's Question: {search_query}\nAnswer:"
        with st.spinner("Generating answer..."):
            answer = llm(prompt)
        if THEME_LOADED:
            create_material_card(answer, "🌐 Web Search Results", "✅")
        else:
            st.success("✅ BRIX's Answer:")
            st.markdown(answer)
#----------Ai agent creation section----------
elif mode == "🤖 Create AI Agents":
    if THEME_LOADED:
        create_material_card(
            "Design and deploy custom AI agents tailored to your specific needs.",
            "🛠️ Agent Builder",
            "🤖"
        )
    else:
        st.subheader("🛠️ Build Your AI Agent")

    with st.form("agent_form"):
        agent_name = st.text_input("🤖 Agent Name", placeholder="e.g., SheetBot")
        agent_goal = st.text_area("🎯 Agent Goal", placeholder="e.g., Analyze sales data from Excel files")
        agent_prompt = st.text_area("🧠 Default Prompt", placeholder="e.g., Summarize this spreadsheet and give key trends.")

        create = st.form_submit_button("🚀 Create Agent")

    if create:
        if not agent_name or not agent_goal:
            if THEME_LOADED:
                material_alert("Agent name and goal are required.", "warning")
            else:
                st.error("Agent name and goal are required.")
        else:
            agent_config = {
                "name": agent_name,
                "goal": agent_goal,
                "default_prompt": agent_prompt
            }
            st.session_state.current_agent = agent_config
            if THEME_LOADED:
                material_alert(f"Agent '{agent_name}' created successfully! 🤖", "success")
            else:
                st.success(f"✅ Agent '{agent_name}' created!")

    if "current_agent" in st.session_state:
        agent = st.session_state.current_agent
        st.info(f"👨‍💻 Talking to Agent: **{agent['name']}**\n\n{agent['goal']}")

        user_task = st.text_input("💬 Ask your agent:")
        if user_task:
            full_prompt = f"Agent Goal: {agent['goal']}\n\n{agent['default_prompt']}\n\nUser Input: {user_task}\n\nAgent Response:"
            with st.spinner("Agent is working..."):
                response = llm(full_prompt)
            st.markdown(f"**{agent['name']}:** {response}")

# --- Monitor Google Sheet ---
elif mode == "📡 Monitor Google Sheet":
    if THEME_LOADED:
        create_material_card(
            "Set up real-time monitoring of Google Sheets with instant Telegram notifications.",
            "📡 Sheet Monitor",
            "⚡"
        )
    else:
        st.subheader("📡 Real-Time Sheet Monitor")
        st.info("BRIX will monitor your Google Sheet and send a Telegram message when a new row is added.")

    sheet_link = st.text_input("🔗 Paste Google Sheet link (anyone with link can view)")
    interval = st.slider("🔁 Check every X seconds", 10, 120, 30)
    start_monitoring = st.button("🚀 Start Monitoring")

    def get_google_sheet_csv(sheet_url):
        try:
            file_id = sheet_url.split("/d/")[1].split("/")[0]
            export_url = f"https://docs.google.com/spreadsheets/d/{file_id}/export?format=csv"
            df = pd.read_csv(export_url)
            return df
        except Exception as e:
            st.error(f"❌ Error loading sheet: {e}")
            return None

    if start_monitoring and sheet_link:
        if THEME_LOADED:
            material_alert("Monitoring started successfully! Keep this tab open. 📡", "info")
        else:
            st.success("✅ Monitoring started. Keep this tab open.")
        prev_row_count = 0
        placeholder = st.empty()

        while True:
            df = get_google_sheet_csv(sheet_link)
            if df is not None:
                current_row_count = len(df)
                if current_row_count > prev_row_count:
                    new_rows = df.iloc[prev_row_count:]
                    for _, row in new_rows.iterrows():
                        row_msg = "\n".join([f"{col}: {row[col]}" for col in df.columns])
                        msg = f"📡 New Row Detected:\n\n{row_msg}"
                        send_telegram_message(msg)
                        placeholder.success(f"✅ New row sent to Telegram:\n\n{row_msg}")
                    prev_row_count = current_row_count
            time.sleep(interval)
