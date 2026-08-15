import os
import html
import json
from textwrap import dedent

import streamlit as st
import streamlit.components.v1 as components
from dotenv import load_dotenv
from streamlit_mic_recorder import speech_to_text

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage

from memory.memory_manager import MemoryManager


# ============================================================
# ENVIRONMENT
# ============================================================

load_dotenv()


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="MemoraAI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    dedent(
        """
        <style>

        /* =========================
           GLOBAL
        ========================= */

        .stApp {
            background:
                linear-gradient(
                    135deg,
                    #f8fafc 0%,
                    #eef2ff 50%,
                    #f8fafc 100%
                );
        }

        .block-container {
            max-width: 1250px;
            padding-top: 1.5rem;
            padding-bottom: 5rem;
        }


        /* =========================
           HEADER
        ========================= */

        .memora-header {
            background: rgba(255, 255, 255, 0.95);
            border: 1px solid #e2e8f0;
            border-radius: 24px;
            padding: 1.4rem 1.7rem;
            margin-bottom: 0.8rem;
            box-shadow: 0 8px 28px rgba(15, 23, 42, 0.05);
        }

        .memora-title {
            color: #0f172a;
            font-size: 2.25rem;
            font-weight: 800;
            letter-spacing: -0.04em;
            line-height: 1.2;
        }

        .memora-subtitle {
            color: #64748b;
            font-size: 1rem;
            margin: 0.5rem 0 1.3rem 0;
        }


        /* =========================
           STATUS
        ========================= */

        .status-card {
            background: rgba(255, 255, 255, 0.92);
            border: 1px solid #e2e8f0;
            border-radius: 17px;
            padding: 0.8rem 1.1rem;
            margin-bottom: 1.2rem;
            color: #334155;
            font-size: 0.92rem;
            box-shadow: 0 3px 14px rgba(15, 23, 42, 0.03);
        }

        .status-ready {
            color: #166534;
            font-weight: 600;
        }

        .status-warning {
            color: #92400e;
            font-weight: 600;
        }


        /* =========================
           VOICE OUTPUT CARD
        ========================= */

        .voice-card {
            background: rgba(255, 255, 255, 0.94);
            border: 1px solid #e2e8f0;
            border-radius: 18px;
            padding: 1rem 1.15rem;
            margin-bottom: 1rem;
            box-shadow: 0 4px 18px rgba(15, 23, 42, 0.04);
        }

        .voice-card-title {
            color: #1e293b;
            font-size: 1rem;
            font-weight: 700;
            margin-bottom: 0.2rem;
        }

        .voice-card-description {
            color: #64748b;
            font-size: 0.82rem;
            margin-bottom: 0.7rem;
        }


        /* =========================
           VOICE TOGGLE
        ========================= */

        [data-testid="stWidgetLabel"] p {
            color: #334155 !important;
        }

        [data-testid="stToggle"] label {
            color: #334155 !important;
        }

        [data-testid="stToggle"] p {
            color: #334155 !important;
            font-weight: 600 !important;
        }

        .voice-on {
            background: #dcfce7;
            color: #166534;
            border: 1px solid #bbf7d0;
            border-radius: 12px;
            padding: 0.55rem 1rem;
            text-align: center;
            font-weight: 700;
        }

        .voice-off {
            background: #f1f5f9;
            color: #475569;
            border: 1px solid #e2e8f0;
            border-radius: 12px;
            padding: 0.55rem 1rem;
            text-align: center;
            font-weight: 700;
        }


        /* =========================
           CHAT
        ========================= */

        [data-testid="stChatMessage"] {
            border-radius: 17px;
            padding: 0.7rem 0.9rem;
            margin-bottom: 0.7rem;
        }

        [data-testid="stChatMessage"] p {
            color: #1e293b;
            line-height: 1.6;
        }


        /* =========================
           CHAT INPUT
        ========================= */

        [data-testid="stChatInput"] {
            border-radius: 16px;
        }

        [data-testid="stChatInput"] textarea {
            color: #1e293b !important;
        }

        [data-testid="stChatInput"] textarea::placeholder {
            color: #94a3b8 !important;
        }


        /* =========================
           MICROPHONE
        ========================= */

        .voice-helper {
            text-align: center;
            color: #64748b;
            font-size: 0.8rem;
            margin: 0.35rem 0 0.55rem 0;
        }


        /* =========================
           BUTTONS
        ========================= */

        .stButton > button {
            border-radius: 12px;
            border: 1px solid #e2e8f0;
            color: #334155;
            transition: all 0.2s ease;
        }

        .stButton > button:hover {
            border-color: #818cf8;
            transform: translateY(-1px);
        }


        /* =========================
           SIDEBAR
        ========================= */

        section[data-testid="stSidebar"] {
            background: #f8fafc;
            border-right: 1px solid #e2e8f0;
        }

        .sidebar-title {
            color: #1e293b;
            font-size: 1.2rem;
            font-weight: 750;
        }

        .memory-card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 15px;
            padding: 0.85rem;
            margin-bottom: 0.65rem;
            box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
        }

        .memory-text {
            color: #1e293b;
            font-size: 0.9rem;
            line-height: 1.45;
        }

        .memory-category {
            display: inline-block;
            margin-top: 0.45rem;
            padding: 0.18rem 0.55rem;
            border-radius: 999px;
            background: #eef2ff;
            color: #4338ca;
            font-size: 0.7rem;
            font-weight: 700;
        }

        .memory-date {
            color: #94a3b8;
            font-size: 0.68rem;
            margin-top: 0.35rem;
        }

        .soft-divider {
            height: 1px;
            background: #e2e8f0;
            margin: 1rem 0;
        }


        /* =========================
           ALERT TEXT
        ========================= */

        [data-testid="stAlert"] {
            border-radius: 14px;
        }

        </style>
        """
    ),
    unsafe_allow_html=True,
)


# ============================================================
# SESSION STATE
# ============================================================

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


# ============================================================
# HEADER
# ============================================================

st.markdown(
    dedent(
        """
        <div class="memora-header">
            <div class="memora-title">
                🧠 MemoraAI
            </div>
        </div>
        """
    ),
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="memora-subtitle">
        Your personal AI assistant with long-term memory
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# API KEY
# ============================================================

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error(
        "GOOGLE_API_KEY not found. Check your .env file."
    )
    st.stop()


# ============================================================
# GEMINI
# ============================================================

llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    google_api_key=api_key,
    temperature=0.7,
)


# ============================================================
# TEXT TO SPEECH
# ============================================================

def speak_text(text: str):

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
        height=0,
    )


# ============================================================
# STATUS
# ============================================================

if st.session_state.gemini_quota_exhausted:

    st.markdown(
        """
        <div class="status-card">
            ⚠️ <span class="status-warning">
            Gemini quota unavailable
            </span>
            &nbsp;·&nbsp;
            🧠 Your saved memories are safe
        </div>
        """,
        unsafe_allow_html=True,
    )

else:

    st.markdown(
        """
        <div class="status-card">
            🟢 <span class="status-ready">
            MemoraAI ready
            </span>
            &nbsp;·&nbsp;
            🧠 Long-term memory enabled
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# SIDEBAR — MEMORY BANK
# ============================================================

with st.sidebar:

    st.markdown(
        '<div class="sidebar-title">🧠 Memory Bank</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="soft-divider"></div>',
        unsafe_allow_html=True,
    )

    try:

        memory_records = (
            st.session_state
            .memory_manager
            .store
            .get_all_memory_records()
        )

    except Exception:

        memory_records = {}

    if not memory_records:
        memory_records = {}

    memory_ids = memory_records.get("ids") or []
    memory_documents = memory_records.get("documents") or []
    memory_metadatas = memory_records.get("metadatas") or []

    if memory_documents:

        st.caption(
            f"{len(memory_documents)} long-term memories saved"
        )

        st.markdown(
            '<div class="soft-divider"></div>',
            unsafe_allow_html=True,
        )

        for index, memory in enumerate(memory_documents):

            memory_id = (
                memory_ids[index]
                if index < len(memory_ids)
                else f"memory_{index}"
            )

            metadata = (
                memory_metadatas[index]
                if index < len(memory_metadatas)
                else {}
            )

            if metadata is None:
                metadata = {}

            if not isinstance(metadata, dict):
                metadata = {}

            category = metadata.get(
                "category",
                "general",
            )

            created_at = metadata.get(
                "created_at"
            )

            safe_memory = html.escape(
                str(memory)
            )

            safe_category = html.escape(
                str(category)
            )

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
                unsafe_allow_html=True,
            )

            if st.button(
                "🗑️ Delete",
                key=f"delete_memory_{memory_id}",
                use_container_width=True,
            ):

                try:

                    (
                        st.session_state
                        .memory_manager
                        .store
                        .delete_memory_by_id(
                            memory_id
                        )
                    )

                except Exception as e:

                    st.error(
                        f"Could not delete memory: {e}"
                    )

                st.rerun()

        st.markdown(
            '<div class="soft-divider"></div>',
            unsafe_allow_html=True,
        )

        if st.button(
            "🧹 Clear All Memories",
            use_container_width=True,
        ):

            st.session_state.confirm_clear_memories = True

        if st.session_state.confirm_clear_memories:

            st.warning(
                "This permanently deletes all memories."
            )

            confirm_col1, confirm_col2 = st.columns(2)

            with confirm_col1:

                if st.button(
                    "Delete",
                    use_container_width=True,
                    key="confirm_delete_all",
                ):

                    try:

                        (
                            st.session_state
                            .memory_manager
                            .store
                            .clear_all_memories()
                        )

                    except Exception as e:

                        st.error(
                            f"Could not clear memories: {e}"
                        )

                    st.session_state.confirm_clear_memories = False

                    st.rerun()

            with confirm_col2:

                if st.button(
                    "Cancel",
                    use_container_width=True,
                    key="cancel_delete_all",
                ):

                    st.session_state.confirm_clear_memories = False

                    st.rerun()

    else:

        st.info(
            "No memories yet. Start chatting and "
            "MemoraAI will remember useful information."
        )


# ============================================================
# VOICE OUTPUT
# ============================================================

st.markdown(
    dedent(
        """
        <div class="voice-card">
            <div class="voice-card-title">
                🔊 Voice Output
            </div>
            <div class="voice-card-description">
                Choose whether MemoraAI should speak its responses.
            </div>
        </div>
        """
    ),
    unsafe_allow_html=True,
)

voice_col1, voice_col2 = st.columns(
    [4, 1],
    vertical_alignment="center",
)

with voice_col1:

    voice_enabled = st.toggle(
        "Speak AI responses",
        value=st.session_state.voice_output_enabled,
        key="voice_output_toggle",
    )

    st.session_state.voice_output_enabled = voice_enabled

with voice_col2:

    if voice_enabled:

        st.markdown(
            '<div class="voice-on">🔊 ON</div>',
            unsafe_allow_html=True,
        )

    else:

        st.markdown(
            '<div class="voice-off">🔇 OFF</div>',
            unsafe_allow_html=True,
        )


# ============================================================
# CHAT HISTORY
# ============================================================

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )


# ============================================================
# VOICE INPUT HELPER
# ============================================================

st.markdown(
    """
    <div class="voice-helper">
        🎤 Use the microphone for voice input
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# INPUT AREA
# ============================================================

input_col1, input_col2 = st.columns(
    [6, 1],
    vertical_alignment="center",
)

with input_col1:

    typed_prompt = st.chat_input(
        "Ask MemoraAI anything..."
    )

with input_col2:

    voice_prompt = speech_to_text(
        language="en",
        start_prompt="🎤",
        stop_prompt="⏹️",
        just_once=True,
        key="voice_input",
    )


# ============================================================
# SELECT PROMPT
# ============================================================

prompt = voice_prompt or typed_prompt


# ============================================================
# PROCESS PROMPT
# ============================================================

if prompt:

    prompt = str(prompt).strip()

    if not prompt:
        st.stop()

    # ========================================================
    # USER MESSAGE
    # ========================================================

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt,
        }
    )

    with st.chat_message("user"):

        st.markdown(prompt)


    # ========================================================
    # MEMORY EXTRACTION
    # ========================================================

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

            else:

                st.warning(
                    "⚠️ Memory extraction is temporarily unavailable."
                )


    # ========================================================
    # RETRIEVE RELEVANT MEMORIES
    # ========================================================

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


    # ========================================================
    # GEMINI QUOTA UNAVAILABLE
    # ========================================================

    if st.session_state.gemini_quota_exhausted:

        answer = (
            "⚠️ Gemini's free-tier API quota has been reached.\n\n"
            "Your saved memories are safe. "
            "Please try again when the quota becomes available."
        )

        with st.chat_message("assistant"):

            st.markdown(answer)

        # Speak only when enabled
        if st.session_state.voice_output_enabled:

            speak_text(answer)


    # ========================================================
    # GEMINI AVAILABLE
    # ========================================================

    else:

        chat_history = []


        # ====================================================
        # MEMORY CONTEXT
        # ====================================================

        if relevant_memories:

            memory_context = (
                "Relevant information remembered about the user:\n\n"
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


        # ====================================================
        # CONVERSATION HISTORY
        # ====================================================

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


        # ====================================================
        # GEMINI RESPONSE
        # ====================================================

        answer = None

        with st.chat_message("assistant"):

            try:

                with st.spinner("Thinking..."):

                    response = llm.invoke(
                        chat_history
                    )


                # ============================================
                # RESPONSE EXTRACTION
                # ============================================

                content = response.content

                if isinstance(content, str):

                    answer = content

                elif isinstance(content, list):

                    parts = []

                    for item in content:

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

                    answer = str(content)


                if not answer:

                    answer = (
                        "I received an empty response from Gemini. "
                        "Please try again."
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
                        "⚠️ Gemini's free-tier API quota "
                        "has been reached.\n\n"
                        "Your saved memories are safe. "
                        "Please try again when the quota "
                        "becomes available."
                    )

                else:

                    answer = (
                        "⚠️ Something went wrong while "
                        "connecting to Gemini.\n\n"
                        f"Error: {error_text}"
                    )


            # ============================================
            # DISPLAY ANSWER
            # ============================================

            st.markdown(answer)


            # ============================================
            # TEXT TO SPEECH
            # ============================================

            if (
                answer
                and st.session_state.voice_output_enabled
            ):

                speak_text(answer)


    # ========================================================
    # SAVE ASSISTANT MESSAGE
    # ========================================================

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
        }
    )


    # ========================================================
    # REFRESH SIDEBAR IF NEW MEMORY
    # ========================================================

    if new_memory:

        st.rerun()