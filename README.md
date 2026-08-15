\# 🧠 MemoraAI



\*\*MemoraAI\*\* is a personal AI assistant built with \*\*Streamlit, Google Gemini, LangChain, and ChromaDB\*\* that can remember useful information about the user across conversations.



Instead of treating every message as completely new, MemoraAI extracts important information, stores it as long-term memory, retrieves relevant memories when needed, and uses them to make responses more personalized.



\## ✨ Features



\* 🧠 \*\*Long-Term Memory\*\* — Stores useful information about the user.

\* 🔎 \*\*Relevant Memory Retrieval\*\* — Retrieves memories related to the current query.

\* 🏷️ \*\*Automatic Categorization\*\* — Categorizes memories into profile, goal, skill, preference, career, interest, and general.

\* ♻️ \*\*Duplicate Detection\*\* — Prevents the same memory from being stored repeatedly.

\* 🔄 \*\*Preference Conflict Handling\*\* — Removes outdated conflicting programming-language preferences.

\* 💬 \*\*AI Chat\*\* — Uses Google Gemini for conversational responses.

\* 🎤 \*\*Voice Input\*\* — Allows users to interact using speech.

\* 🔊 \*\*Text-to-Speech\*\* — Reads AI responses aloud.

\* 🗑️ \*\*Memory Management\*\* — Users can delete individual memories.

\* 🧹 \*\*Clear All Memories\*\* — Allows users to remove all stored memories.

\* 🖥️ \*\*Interactive UI\*\* — Clean Streamlit-based interface with a dedicated memory sidebar.

\* 🔐 \*\*Environment Variable Protection\*\* — API keys are stored through `.env` and excluded from Git.



\## 🛠️ Tech Stack



| Technology             | Purpose                         |

| ---------------------- | ------------------------------- |

| Python                 | Core programming language       |

| Streamlit              | Web application and UI          |

| Google Gemini          | Large language model            |

| LangChain              | LLM integration                 |

| ChromaDB               | Long-term vector memory storage |

| Python-dotenv          | Environment variable management |

| Streamlit Mic Recorder | Voice input                     |



\## 🏗️ Project Structure



```text

memora-ai/

│

├── app.py

├── requirements.txt

├── .gitignore

├── README.md

│

└── memory/

&#x20;   ├── \_\_init\_\_.py

&#x20;   ├── memory\_manager.py

&#x20;   ├── memory\_extractor.py

&#x20;   └── vector\_store.py

```



\## 🔄 How It Works



```text

User Message

&#x20;    │

&#x20;    ▼

Memory Extraction

&#x20;    │

&#x20;    ▼

Important Information?

&#x20;  ┌─┴─┐

&#x20; Yes  No

&#x20;  │

&#x20;  ▼

Categorization

&#x20;  │

&#x20;  ▼

Duplicate / Conflict Check

&#x20;  │

&#x20;  ▼

ChromaDB Memory Store

&#x20;  │

&#x20;  └──────────────┐

&#x20;                 ▼

&#x20;            User Query

&#x20;                 │

&#x20;                 ▼

&#x20;       Relevant Memory Retrieval

&#x20;                 │

&#x20;                 ▼

&#x20;       Gemini + Conversation

&#x20;                 │

&#x20;                 ▼

&#x20;            AI Response

```



\## 🧠 Memory Categories



MemoraAI automatically categorizes saved memories into:



\* \*\*Profile\*\* — Personal information such as name or location.

\* \*\*Goal\*\* — Goals and plans.

\* \*\*Skill\*\* — Programming and technical skills.

\* \*\*Preference\*\* — Likes, dislikes, and preferences.

\* \*\*Career\*\* — Internship, job, resume, and interview-related information.

\* \*\*Interest\*\* — Projects and areas of interest.

\* \*\*General\*\* — Information that does not fit another category.



\## 🔐 Environment Setup



Create a `.env` file in the project root:



```env

GOOGLE\_API\_KEY=your\_google\_gemini\_api\_key

```



The `.env` file is excluded through `.gitignore` and should \*\*never be committed to GitHub\*\*.



\## 🚀 Installation



Clone the repository and enter the project directory:



```bash

git clone <your-repository-url>

cd memora-ai

```



Create and activate a virtual environment:



```bash

python -m venv venv

```



\### Windows



```powershell

venv\\Scripts\\activate

```



Install dependencies:



```bash

pip install -r requirements.txt

```



\## ▶️ Run the Application



Start the Streamlit application:



```bash

streamlit run app.py

```



The application will open in your browser.



\## 🧪 Testing



The project includes testing for important memory functionality such as:



\* Memory storage

\* Memory retrieval

\* Duplicate detection

\* Preference conflict handling

\* Automatic memory categorization



\## ⚠️ Gemini API Quota



MemoraAI uses the Google Gemini API. If the available free-tier quota is exhausted, AI responses may temporarily become unavailable.



The application handles quota errors gracefully and keeps previously stored memories safe.



\## 🔮 Future Improvements



Possible future improvements include:



\* Better semantic conflict detection

\* More advanced memory ranking

\* Conversation summarization

\* User authentication

\* Persistent cloud storage

\* Improved voice interaction

\* Memory editing

\* Memory importance scoring

\* Multi-user support





