# AI Study Material Generator

A professional, full-stack AI-powered study companion that converts topics, syllabus outlines, or documents (PDF, DOCX, TXT) into high-quality summarized notes, interactive flashcards, dynamic quizzes, and mastery revision plans.

## 🚀 Key Features
- **File Processing**: Extraction from PDF, DOCX, and Text files.
- **AI Generation Engine**: Uses GPT-4o for summaries, structured nodes, and revision plans.
- **Adaptive Difficulty**: Select between Beginner, Intermediate, and Advanced.
- **Integrated Quiz Engine**: Interactive MCQs with scoring, explanations, and confetti for high scores.
- **Flashcard Deck**: Premium 3D flip-card animation for active recall.
- **PDF Export**: Generate professional PDF reports of your study materials and flashcards.

## 🛠️ Tech Stack
- **Backend**: FastAPI (Python 3.10+), PyMuPDF, OpenAI, FPDF2.
- **Frontend**: React 18, Vite, TailwindCSS, Framer Motion, Lucide Icons.

## 📦 Installation & Setup

### 1. Backend Setup
1. Navigate to the `backend` directory:
   ```bash
   cd backend
   ```
2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up your environment variables:
   - Create a `.env` file in the `backend` folder.
   - Add your OpenAI API key: `OPENAI_API_KEY=sk-xxxx...`

5. Start the FastAPI server:
   ```bash
   python main.py
   ```
   The backend will run on `http://localhost:8000`.

### 2. Frontend Setup
1. Navigate to the `frontend` directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the Vite development server:
   ```bash
   npm run dev
   ```
   The frontend will run on `http://localhost:5173`.

## 🧪 Sample Inputs
- **Topic**: "Quantum Computing for Dummies"
- **Difficulty**: Intermediate
- **Style**: Conceptual
- **Length**: Medium
- **PDF**: Try uploading a research paper or a textbook chapter.

## 📂 Project Structure
```
├── backend/
│   ├── main.py              # FastAPI Routes
│   ├── ai_engine.py         # OpenAI GPT logic
│   ├── input_processing.py  # PDF/DOCX Parsing
│   ├── quiz_generator.py    # Scoring logic
│   ├── utils.py             # PDF Export utilities
│   └── requirements.txt     # Python packages
├── frontend/
│   ├── src/
│   │   ├── components/      # UI Components (Quiz, Flashcards, etc)
│   │   ├── App.tsx          # Main App logic
│   │   └── api.ts           # Axios API caller
│   ├── tailwind.config.js   # Custom Theme & Animations
│   └── index.html           # Main entry
└── README.md
```
