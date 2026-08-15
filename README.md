# 🧠 MemoraAI

> A personal AI assistant with long-term memory, intelligent memory management, voice input, and optional voice output.

MemoraAI is a Streamlit-based AI assistant designed to remember useful information about the user across conversations.

Instead of treating every conversation as a fresh session, MemoraAI stores relevant user information as long-term memories, categorizes those memories, retrieves relevant information when needed, and provides context-aware responses using Google's Gemini API.

---

## ✨ Features

* 🧠 **Long-term memory**

  * Stores useful information about the user.
  * Memories persist across application sessions.

* 🔎 **Semantic memory retrieval**

  * Retrieves relevant stored memories for a new user query.
  * Uses ChromaDB as the vector database.

* 🧩 **Intelligent memory management**

  * Extracts useful information from user messages.
  * Detects duplicate memories.
  * Handles preference conflicts.
  * Categorizes memories.

* 🏷️ **Memory categorization**

  * Profile
  * Goal
  * Skill
  * Career
  * Preference
  * General

* 🎤 **Voice input**

  * Users can interact with MemoraAI using microphone input.

* 🔊 **Optional voice output**

  * AI responses can be spoken aloud.
  * Voice output can be turned ON or OFF using the UI toggle.

* 💬 **Conversational interface**

  * Chat-style interaction using Streamlit.

* 🗑️ **Memory management UI**

  * View saved memories.
  * Delete individual memories.
  * Clear all memories.

* 🛡️ **Graceful Gemini quota handling**

  * Detects Gemini API quota exhaustion.
  * Prevents the application from crashing.
  * Keeps previously saved memories safe.

---

# 🏗️ System Architecture

```text
                         ┌──────────────────────┐
                         │        User          │
                         └──────────┬───────────┘
                                    │
                         Text / Voice Input
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │    Streamlit UI      │
                         │       app.py         │
                         └──────────┬───────────┘
                                    │
                                    ▼
                         ┌──────────────────────┐
                         │   Memory Manager     │
                         │  memory_manager.py   │
                         └───────┬───────┬──────┘
                                 │       │
                    Extract      │       │ Retrieve
                                 │       │
                                 ▼       ▼
                    ┌────────────────┐  ┌────────────────┐
                    │ Memory         │  │ ChromaDB       │
                    │ Extractor      │  │ Vector Store   │
                    │                │  │                │
                    │ memory_        │  │ vector_store.py│
                    │ extractor.py   │  │                │
                    └───────┬────────┘  └───────┬────────┘
                            │                   │
                            │ Save              │ Relevant
                            ▼                   │ Memories
                    ┌───────────────────────────┘
                    │
                    ▼
             ┌──────────────────────┐
             │    Gemini LLM        │
             │  Context + Memories  │
             └──────────┬───────────┘
                        │
                        ▼
             ┌──────────────────────┐
             │    AI Response       │
             └──────────┬───────────┘
                        │
                ┌───────┴────────┐
                │                │
                ▼                ▼
          Text Response     Optional Voice
                            Output (TTS)
```

---

# 🔄 How MemoraAI Works

When a user sends a message, the application follows a memory-aware pipeline.

### 1. User sends a message

The user can provide input through:

* Text chat
* Microphone voice input

### 2. Memory extraction

The message is passed to the `MemoryManager`, which determines whether the message contains useful information worth remembering.

For example:

```text
"I am preparing for software engineering internships."
```

can become a long-term goal memory.

Another example:

```text
"My favorite programming language is Python."
```

can become a skill/preference-related memory.

### 3. Duplicate detection

Before saving a new memory, MemoraAI checks whether a similar memory already exists.

This helps prevent unnecessary duplicate memories.

### 4. Preference conflict handling

When a new preference conflicts with an existing preference, the memory manager can update the stored information instead of keeping contradictory memories.

For example:

```text
Existing:
"I like Python."

New:
"I prefer Java over Python."
```

The system can replace the outdated preference instead of storing both as active preferences.

### 5. Memory categorization

Useful memories are categorized to make the memory bank easier to understand.

Example categories include:

```text
profile
goal
skill
career
preference
general
```

### 6. Memory storage

Memories are stored using ChromaDB.

The vector store provides persistent storage and enables relevant memories to be retrieved later.

### 7. Relevant memory retrieval

When a new question arrives, MemoraAI searches the stored memories for information relevant to that query.

For example:

```text
User:
"What kind of projects should I build?"
```

If the system remembers:

```text
"I enjoy building AI applications."
"Loves building machine learning projects."
```

those memories can be included as context for the Gemini model.

### 8. Gemini response generation

The retrieved memories are combined with the conversation context and sent to Gemini.

Gemini then generates the final response.

### 9. Optional voice output

The generated response can optionally be spoken using browser speech synthesis.

Users can control this using the **Voice Output ON/OFF** toggle.

---

# 🧠 Memory Architecture

MemoraAI separates memory management from the user interface.

```text
User Message
     │
     ▼
MemoryManager
     │
     ├── Memory Extraction
     │
     ├── Duplicate Detection
     │
     ├── Conflict Handling
     │
     ├── Categorization
     │
     └── Storage
            │
            ▼
        ChromaDB
            │
            ▼
     Relevant Memories
            │
            ▼
       Gemini Context
```

This separation makes the memory system easier to maintain and extend independently of the Streamlit UI.

---

# 🗂️ Project Structure

```text
memora-ai/
│
├── app.py
│
├── memory/
│   ├── memory_extractor.py
│   ├── memory_manager.py
│   └── vector_store.py
│
├── requirements.txt
├── README.md
├── .gitignore
│
├── .env                 # Local only - not committed
├── chroma_db/           # Local vector database - not committed
└── venv/                # Local virtual environment - not committed
```

### `app.py`

Main Streamlit application.

Responsible for:

* User interface
* Chat interaction
* Voice input
* Voice output
* Gemini interaction
* Memory bank UI
* Memory deletion
* Quota handling
* Session state

### `memory/memory_extractor.py`

Responsible for extracting useful long-term information from user messages using the Gemini model.

### `memory/memory_manager.py`

Acts as the main memory orchestration layer.

Responsible for:

* Saving user memories
* Duplicate detection
* Preference conflict handling
* Memory categorization
* Relevant memory retrieval

### `memory/vector_store.py`

Handles interaction with ChromaDB.

Responsible for:

* Adding memories
* Retrieving memories
* Listing memories
* Deleting memories
* Clearing stored memories

---

# 🛠️ Tech Stack

| Technology                  | Purpose                                      |
| --------------------------- | -------------------------------------------- |
| Python                      | Core programming language                    |
| Streamlit                   | Web application UI                           |
| LangChain                   | LLM integration and message handling         |
| Gemini API                  | AI response generation and memory extraction |
| ChromaDB                    | Vector database / persistent memory storage  |
| streamlit-mic-recorder      | Voice input                                  |
| Browser SpeechSynthesis API | Voice output                                 |
| python-dotenv               | Environment variable management              |

---

# 🎤 Voice Interaction

MemoraAI supports both voice input and voice output.

### Voice Input

The microphone interface uses:

```text
streamlit-mic-recorder
```

The recorded speech is converted into text and processed through the same memory-aware pipeline as typed input.

### Voice Output

AI responses can be spoken using the browser's built-in:

```text
SpeechSynthesis API
```

Voice output is optional.

The user can switch between:

```text
🔊 ON
🔇 OFF
```

without affecting the normal text response.

---

# 🔐 Environment Variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

The `.env` file must never be committed to GitHub.

It is already excluded through `.gitignore`.

---

# ⚙️ Installation

## 1. Clone the repository

```bash
git clone https://github.com/Akshitarabya/memora-ai.git
cd memora-ai
```

## 2. Create a virtual environment

```bash
python -m venv venv
```

## 3. Activate the environment

### Windows

```bash
venv\Scripts\activate
```

### macOS / Linux

```bash
source venv/bin/activate
```

## 4. Install dependencies

```bash
pip install -r requirements.txt
```

## 5. Configure the Gemini API key

Create `.env`:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

## 6. Run the application

```bash
streamlit run app.py
```

The application will open in the browser.

---

# 🧪 Testing

The core memory functionality was manually tested during development.

### Memory Store

Tested:

* Retrieving all memories
* Adding memories
* Persistent memory storage

### Duplicate Detection

Tested with:

```text
"my name is akshita"
```

Result:

```text
True
```

for an existing memory.

A completely different statement correctly returned:

```text
False
```

### Preference Conflict

Tested the transition from:

```text
"I like Python"
```

to:

```text
"I prefer Java."
```

The previous conflicting preference was removed successfully.

### Memory Categorization

Tested examples for:

```text
Goal
Profile
Skill
Career
Preference
```

### Voice Testing

Tested:

* Voice recording
* Voice-to-text input
* AI response generation
* Voice output
* Voice output ON/OFF control

### Gemini API Testing

A direct Gemini test successfully returned:

```text
OK
```

The application also handles Gemini free-tier quota exhaustion gracefully instead of crashing.

---

# 🛡️ Quota Handling

MemoraAI detects Gemini API quota errors such as:

```text
RESOURCE_EXHAUSTED
429
```

When the free-tier quota is unavailable:

* The application remains usable.
* Previously saved memories are preserved.
* The user receives a clear quota message.
* The application avoids repeatedly attempting unavailable Gemini requests.

This prevents quota-related failures from breaking the entire application.

---

# 💡 Example Interaction

### User

```text
I am preparing for software engineering internships.
```

### MemoraAI

The information can be stored as a long-term goal.

Later:

### User

```text
What should I focus on for my preparation?
```

MemoraAI can retrieve the stored goal and use it as context while generating the response.

---

# 🎯 Why This Project?

Most basic chatbot applications are stateless.

Every new conversation starts with little or no knowledge of the user.

MemoraAI explores a more practical architecture:

```text
LLM
+
Persistent Memory
+
Semantic Retrieval
+
Memory Management
+
Voice Interaction
```

The goal is to build an assistant that can maintain useful user context instead of treating every message independently.

---

# 🚀 Future Improvements

Possible future extensions include:

* More advanced memory ranking
* Memory importance scoring
* Memory expiration
* Better temporal memory handling
* Conversation summarization
* Multiple memory types
* Improved voice interaction
* Streaming AI responses
* Authentication and multi-user memory
* Cloud-based vector storage
* More advanced agentic workflows

---

# ⚠️ Current Limitations

* Gemini API usage is subject to the selected API tier and quota limits.
* Voice output depends on browser speech synthesis support.
* The current application is designed primarily for a single local user.
* ChromaDB storage is local in the current setup.
* API availability can affect AI-generated responses.

---

