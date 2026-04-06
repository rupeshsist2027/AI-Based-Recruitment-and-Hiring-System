# 🚀 AI-Powered Recruitment & Hiring Automation System

A full-stack, AI-driven automation pipeline designed for modern HR and recruitment teams. This application allows you to create Job Descriptions, upload bulk candidate resumes (PDF/DOCX), parse them intelligently using NLP, calculate semantic matches with the job, rank candidates dynamically, and generate custom AI interview summaries based on missing or present skills.

---

## 🛠️ Step-by-Step: How to Run Manually in Your Terminal

Since you don't have Node.js installed, the system has been perfectly optimized to run on a **Pure Python environment**. You will need to open **TWO separate terminals** to run this locally.

### Terminal 1: Starting the AI Backend (FastAPI)
This terminal will run the "Brain" of the application. It handles the database, NLP processing, and scoring logic.

1. Open your terminal (PowerShell or Command Prompt).
2. Navigate to your project folder and then into `backend`:
   ```bash
   cd "C:\Users\A RUPESH\OneDrive\Desktop\AI-Based Recruitment and Hiring System\backend"
   ```
3. Activate the virtual environment:
   ```bash
   .\venv\Scripts\activate
   ```
   *(You should see `(venv)` appear on the left side of your terminal line).*
4. Start the Uvicorn AI Server:
   ```bash
   uvicorn main:app --reload
   ```
   *✅ Success: You will see a message saying `Application startup complete`. Leave this terminal open!*

---

### Terminal 2: Serving the Stunning React UI
This terminal will host the standalone React Dashboard file so your browser can render it beautifully without any cross-origin (CORS) security issues.

1. Open a **brand new** terminal window.
2. Navigate to the main root folder:
   ```bash
   cd "C:\Users\A RUPESH\OneDrive\Desktop\AI-Based Recruitment and Hiring System"
   ```
3. Launch a lightweight Python web server:
   ```bash
   python -m http.server 3000
   ```
   *✅ Success: You will see a message saying `Serving HTTP on :: port 3000`.*

---

### 🌐 Accessing the Application
Now that both terminals are running:
1. Open Google Chrome, Edge, or Firefox.
2. Type in the following URL and hit Enter:
   **`http://127.0.0.1:3000`**

### 🧪 Generating Sample Resumes manually
If you ever want to re-generate the dummy John Doe & Alice Smith resumes:
1. Open a terminal to your `sample_data` directory.
2. Run the generator script:
   ```bash
   ..\backend\venv\Scripts\python.exe create_samples.py
   ```
