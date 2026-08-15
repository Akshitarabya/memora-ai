import os
import html
import json

import streamlit as st
import streamlit.components.v1 as components
from dotenv import load_dotenv
from streamlit_mic_recorder import speech_to_text

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage

from memory.memory_manager import MemoryManager


# ==================================================
# Environment
# ==================================================

load_dotenv()


# ==================================================
# Page Configuration
# ==================================================

st.set_page_config(
    page_title="MemoraAI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# Custom UI
# ==================================================

st.markdown(
    """
    <style>

    .stApp {
        background: linear-gradient(
            135deg,
            #f8fafc 0%,
            #eef2ff 50%,
            #f8fafc 100%
        );
    }

    .block-container {
        max-width: 1200px;
        padding-top: 2rem;
        padding-bottom: 5rem;
    }

    .memora-header {
        padding: 1.5rem 1.75rem;
        border-radius: 22px;
        background: rgba(255, 255, 255, 0.88);
        border: 1px solid rgba(99, 102, 241, 0.12);
        box-shadow: 0 8px 30px rgba(15, 23, 42, 0.06);
        margin-bottom: 0.4rem;
    }

    .memora-title {
        font-size: 2.2rem;
        font-weight: 800;
        margin: 0;
        letter-spacing: -0.03em;
        color: #1e293b;
    }

    .memora-subtitle {
        margin-top: 0.8rem;
        margin-bottom: 1.5rem;
        color: #64748b;
        font-size: 1rem;
    }

    .status-card {
        padding: 0.75rem 1rem;
        border-radius: 14px;
        background: rgba(255, 255, 255, 0.8);
        border: 1px solid rgba(15, 23, 42, 0.08);
        margin-bottom: 1rem;
        color: #475569;
        font-size: 0.9rem;
    }

    section[data-testid="stSidebar"] {
        background: #f8fafc;
        border-right: 1px solid #e2e8f0;
    }

    .memory-card {
        padding: 0.85rem;
        border-radius: 15px;
        background: white;
        border: 1px solid #e2e8f0;
        margin-bottom: 0.6rem;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }

    .memory-text {
        font-size: 0.92rem;
        line-height: 1.45;
        color: #1e293b;
    }

    .memory-category {
        display: inline-block;
        margin-top: 0.45rem;
        padding: 0.18rem 0.55rem;
        border-radius: 999px;
        background: #eef2ff;
        color: #4338ca;
        font-size: 0.72rem;
        font-weight: 600;
    }

    .memory-date {
        color: #94a3b8;
        font-size: 0.68rem;
        margin-top: 0.3rem;
    }

    .stButton > button {
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        transition: all 0.2s ease;
    }

    .stButton > button:hover {
        border-color: #818cf8;
        transform: translateY(-1px);
    }

    [data-testid="stChatMessage"] {
        border-radius: 18px;
        padding: 0.5rem 0.75rem;
        margin-bottom: 0.6rem;
    }

    [data-testid="stChatInput"] {
        border-radius: 18px;
    }

    .voice-hint {
        text-align: center;
        color: #64748b;
        font-size: 0.78rem;
        margin-top: 0.25rem;
        margin-bottom: 0.35rem;
    }

    .soft-divider {
        height: 1px;
        background: #e2e8f0;
        margin: 1rem 0;
    }

    .voice-status-on {
        background: #dcfce7;
        color: #166534;
        padding: 0.55rem 1rem;
        border-radius: 12px;
        text-align: center;
        font-weight: 600;
        margin-bottom: 0.7rem;
    }

    .voice-status-off {
        background: #f1f5f9;
        color: #475569;
        padding: 0.55rem 1rem;
        border-radius: 12px;
        text-align: center;
        font-weight: 600;
        margin-bottom: 0.7rem;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ==================================================
# Session State
# ==================================================

if "memory_manager" not in st.session_state:
    st.session_state.memory_manager = MemoryManager()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "gemini_quota_exhausted" not in st.session_state:
    st.session_state.gemini_quota_exhausted = False

if "confirm_clear_memories" not in st.session_state:
    st.session_state.confirm_clear_memories = False

if "voice_output_enabled" not in st.session_state:
    st.session_state.voice_output_enabled = True


# ==================================================
# Header
# ==================================================

st.markdown(
    """
    <div class="memora-header">
        <div class="memora-title">
            🧠 MemoraAI
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="memora-subtitle">
        Your personal AI assistant with long-term memory
    </div>
    """,
    unsafe_allow_html=True
)


# ==================================================
# API Key
# ==================================================

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:

    st.error(
        "GOOGLE_API_KEY not found. Check your .env file."
    )

    st.stop()


# ==================================================
# Gemini
# ==================================================

llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    google_api_key=api_key,
    temperature=0.7
)


# ==================================================
# Text To Speech
# ==================================================

def speak_text(text: str):

    # NEVER speak when voice output is OFF
    if not st.session_state.voice_output_enabled:
        return

    if not text:
        return

    safe_text = json.dumps(str(text))

    components.html(
        f"""
        <script>

        const text = {safe_text};

        if ("speechSynthesis" in window) {{

            window.speechSynthesis.cancel();

            const utterance =
                new SpeechSynthesisUtterance(text);

            utterance.rate = 1.0;
            utterance.pitch = 1.0;
            utterance.volume = 1.0;

            window.speechSynthesis.speak(utterance);
        }}

        </script>
        """,
        height=0
    )


# ==================================================
# Main Status
# ==================================================

if st.session_state.gemini_quota_exhausted:

    st.markdown(
        """
        <div class="status-card">
            ⚠️ Gemini quota unavailable ·
            🧠 Your saved memories are safe
        </div>
        """,
        unsafe_allow_html=True
    )

else:

    st.markdown(
        """
        <div class="status-card">
            🟢 MemoraAI ready ·
            🧠 Long-term memory enabled
        </div>
        """,
        unsafe_allow_html=True
    )


# ==================================================
# Sidebar - Memory Bank
# ==================================================

with st.sidebar:

    st.markdown("## 🧠 Memory Bank")

    memory_records = (
        st.session_state
        .memory_manager
        .store
        .get_all_memory_records()
    )

    # ----------------------------------------------
    # SAFE EXTRACTION
    # ----------------------------------------------

    if not memory_records:
        memory_records = {}

    memory_ids = memory_records.get("ids") or []
    memory_documents = memory_records.get("documents") or []
    memory_metadatas = memory_records.get("metadatas") or []

    # ----------------------------------------------
    # Memories Exist
    # ----------------------------------------------

    if memory_documents:

        st.caption(
            f"{len(memory_documents)} long-term memories saved"
        )

        st.markdown(
            '<div class="soft-divider"></div>',
            unsafe_allow_html=True
        )

        for index, memory in enumerate(memory_documents):

            memory_id = (
                memory_ids[index]
                if index < len(memory_ids)
                else f"memory_{index}"
            )

            # IMPORTANT:
            # metadata can be None
            metadata = (
                memory_metadatas[index]
                if index < len(memory_metadatas)
                else {}
            )

            # FIX FOR:
            # AttributeError: 'NoneType' object has no attribute 'get'
            if metadata is None:
                metadata = {}

            category = metadata.get(
                "category",
                "general"
            )

            created_at = metadata.get(
                "created_at"
            )

            # --------------------------------------
            # Safe HTML
            # --------------------------------------

            safe_memory = html.escape(
                str(memory)
            )

            safe_category = html.escape(
                str(category)
            )

            # --------------------------------------
            # Date
            # --------------------------------------

            formatted_date = ""

            if created_at:

                try:

                    formatted_date = (
                        str(created_at)
                        .replace("T", " ")
                        .split(".")[0]
                    )

                except Exception:

                    formatted_date = ""

            date_html = ""

            if formatted_date:

                date_html = (
                    '<div class="memory-date">'
                    f'📅 {html.escape(formatted_date)}'
                    '</div>'
                )

            # --------------------------------------
            # Memory Card
            # --------------------------------------

            memory_html = (
                '<div class="memory-card">'

                '<div class="memory-text">'
                f'<strong>{index + 1}.</strong> '
                f'{safe_memory}'
                '</div>'

                '<div class="memory-category">'
                f'🏷️ {safe_category}'
                '</div>'

                f'{date_html}'

                '</div>'
            )

            st.markdown(
                memory_html,
                unsafe_allow_html=True
            )

            # --------------------------------------
            # Delete Individual Memory
            # --------------------------------------

            if st.button(
                "🗑️ Delete",
                key=f"delete_memory_{memory_id}",
                use_container_width=True
            ):

                st.session_state.memory_manager.store.delete_memory_by_id(
                    memory_id
                )

                st.rerun()

        # ------------------------------------------
        # Clear All
        # ------------------------------------------

        st.markdown(
            '<div class="soft-divider"></div>',
            unsafe_allow_html=True
        )

        if st.button(
            "🧹 Clear All Memories",
            use_container_width=True
        ):

            st.session_state.confirm_clear_memories = True

        # ------------------------------------------
        # Confirmation
        # ------------------------------------------

        if st.session_state.confirm_clear_memories:

            st.warning(
                "This permanently deletes all memories."
            )

            confirm_col1, confirm_col2 = st.columns(2)

            with confirm_col1:

                if st.button(
                    "Delete",
                    use_container_width=True,
                    key="confirm_delete_all"
                ):

                    (
                        st.session_state
                        .memory_manager
                        .store
                        .clear_all_memories()
                    )

                    st.session_state.confirm_clear_memories = False

                    st.rerun()

            with confirm_col2:

                if st.button(
                    "Cancel",
                    use_container_width=True,
                    key="cancel_delete_all"
                ):

                    st.session_state.confirm_clear_memories = False

                    st.rerun()

    else:

        st.info(
            "No memories yet. Start chatting and "
            "MemoraAI will remember useful information."
        )


# ==================================================
# Voice Output Control
# ==================================================

st.markdown("### 🔊 Voice Output")

voice_col1, voice_col2 = st.columns([3, 1])

with voice_col1:

    st.session_state.voice_output_enabled = st.toggle(
        "Speak AI responses",
        value=st.session_state.voice_output_enabled,
        key="voice_output_toggle"
    )

with voice_col2:

    if st.session_state.voice_output_enabled:

        st.markdown(
            '<div class="voice-status-on">🔊 ON</div>',
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            '<div class="voice-status-off">🔇 OFF</div>',
            unsafe_allow_html=True
        )


if st.session_state.voice_output_enabled:

    st.caption(
        "🔊 AI responses will be spoken."
    )

else:

    st.caption(
        "🔇 AI responses will stay silent."
    )


# ==================================================
# Previous Messages
# ==================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(
            message["content"]
        )


# ==================================================
# Voice Input Helper
# ==================================================

st.markdown(
    """
    <div class="voice-hint">
        🎤 Use the microphone for voice input
    </div>
    """,
    unsafe_allow_html=True
)


# ==================================================
# Chat + Microphone
# ==================================================

col1, col2 = st.columns([6, 1])

with col1:

    typed_prompt = st.chat_input(
        "Ask MemoraAI anything..."
    )

with col2:

    voice_prompt = speech_to_text(
        language="en",
        start_prompt="🎤",
        stop_prompt="⏹️",
        just_once=True,
        key="voice_input"
    )


# ==================================================
# Select Prompt
# ==================================================

prompt = voice_prompt or typed_prompt


# ==================================================
# Process Prompt
# ==================================================

if prompt:

    prompt = str(prompt).strip()

    if not prompt:
        st.stop()

    # ----------------------------------------------
    # User Message
    # ----------------------------------------------

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):

        st.markdown(prompt)

    # ----------------------------------------------
    # Memory Extraction
    # ----------------------------------------------

    new_memory = None

    if not st.session_state.gemini_quota_exhausted:

        try:

            new_memory = (
                st.session_state
                .memory_manager
                .save_user_message(prompt)
            )

        except Exception as e:

            error_text = str(e)

            if (
                "429" in error_text
                or "RESOURCE_EXHAUSTED" in error_text
                or "quota" in error_text.lower()
            ):

                st.session_state.gemini_quota_exhausted = True

                st.warning(
                    "⚠️ Gemini quota reached. "
                    "Your memories are safe."
                )

            else:

                st.warning(
                    "⚠️ Memory extraction is "
                    "temporarily unavailable."
                )

    # ----------------------------------------------
    # Retrieve Memories
    # ----------------------------------------------

    try:

        relevant_memories = (
            st.session_state
            .memory_manager
            .get_relevant_memories(prompt)
        )

    except Exception:

        relevant_memories = []

    if relevant_memories is None:

        relevant_memories = []

    # ==================================================
    # Gemini Quota Unavailable
    # ==================================================

    if st.session_state.gemini_quota_exhausted:

        answer = (
            "⚠️ Gemini's free-tier API quota "
            "has been reached.\n\n"
            "Your saved memories are safe. "
            "The AI response will be available "
            "again when the Gemini quota becomes "
            "available."
        )

        with st.chat_message("assistant"):

            st.markdown(answer)

        speak_text(answer)

    # ==================================================
    # Gemini Available
    # ==================================================

    else:

        chat_history = []

        # ----------------------------------------------
        # Memory Context
        # ----------------------------------------------

        if relevant_memories:

            memory_context = (
                "Relevant information remembered "
                "about the user:\n\n"
                + "\n".join(
                    f"- {memory}"
                    for memory in relevant_memories
                )
                + "\n\n"
                "Use these memories when relevant. "
                "Do not mention that you have memory "
                "unless the user asks."
            )

            chat_history.append(
                HumanMessage(
                    content=memory_context
                )
            )

        # ----------------------------------------------
        # Conversation History
        # ----------------------------------------------

        for message in st.session_state.messages:

            if message["role"] == "user":

                chat_history.append(
                    HumanMessage(
                        content=message["content"]
                    )
                )

            elif message["role"] == "assistant":

                chat_history.append(
                    AIMessage(
                        content=message["content"]
                    )
                )

        # ----------------------------------------------
        # Gemini Response
        # ----------------------------------------------

        answer = None

        with st.chat_message("assistant"):

            try:

                with st.spinner("Thinking..."):

                    response = llm.invoke(
                        chat_history
                    )

                # ----------------------------------
                # Extract Gemini Text
                # ----------------------------------

                if isinstance(
                    response.content,
                    str
                ):

                    answer = response.content

                elif isinstance(
                    response.content,
                    list
                ):

                    parts = []

                    for item in response.content:

                        if isinstance(item, dict):

                            text_part = item.get(
                                "text",
                                ""
                            )

                            if text_part:

                                parts.append(
                                    text_part
                                )

                    answer = "".join(parts)

                else:

                    answer = str(
                        response.content
                    )

                # ----------------------------------
                # Safety fallback
                # ----------------------------------

                if not answer:

                    answer = (
                        "I received an empty response "
                        "from Gemini. Please try again."
                    )

            except Exception as e:

                error_text = str(e)

                if (
                    "429" in error_text
                    or "RESOURCE_EXHAUSTED" in error_text
                    or "quota" in error_text.lower()
                ):

                    st.session_state.gemini_quota_exhausted = True

                    answer = (
                        "⚠️ Gemini's free-tier API "
                        "quota has been reached.\n\n"
                        "Your saved memories are safe. "
                        "Please try again when the "
                        "quota becomes available."
                    )

                else:

                    answer = (
                        "⚠️ Something went wrong "
                        "while connecting to Gemini.\n\n"
                        f"Error: {error_text}"
                    )

            # ------------------------------------------
            # Display Answer
            # ------------------------------------------

            st.markdown(answer)

            # ------------------------------------------
            # Speak Only If ON
            # ------------------------------------------

            if (
                answer
                and st.session_state.voice_output_enabled
            ):

                speak_text(answer)

    # ==================================================
    # Save Assistant Response
    # ==================================================

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    # ==================================================
    # Refresh Sidebar Only When New Memory Saved
    # ==================================================

    if new_memory:

        st.rerun()