# CarbonIQ – Industrial Carbon Reduction & Decision Simulator 🌱

**An AI-powered industrial sustainability platform for carbon footprint analysis, emission monitoring, and intelligent carbon reduction planning.**

## 🌍 About the Project

CarbonIQ is a web-based industrial sustainability platform designed to help manufacturing facilities understand, monitor, and reduce their carbon emissions.

The platform combines carbon footprint calculations, emission hotspot identification, what-if simulations, future emission projections, and Machine Learning-based energy load classification.

The latest update integrates a **Random Forest Machine Learning model** to predict industrial electricity load categories using energy consumption parameters.

## 🚀 Key Features

### 1. Carbon Footprint Scanner
- Calculates monthly carbon footprint.
- Displays total CO₂ equivalent emissions.
- Generates a sustainability score.

### 2. Emission Hotspot Detection
- Identifies major sources of carbon emissions.
- Highlights high-impact emission areas.
- Helps prioritize reduction opportunities.

### 3. What-If Carbon Simulator
- Simulates different carbon reduction strategies.
- Allows users to explore electricity reduction scenarios.
- Estimates potential emission savings.

### 4. Smart Carbon Reduction Planner
- Displays progress tracking based on user inputs.
- Helps monitor sustainability improvement goals.

### 5. Carbon Future Predictor
- Compares Current Path, Improvement Path, and Green Future scenarios.
- Displays illustrative future emission projections.
- Helps visualize potential decarbonization pathways.

### 6. AI-Based Load Type Predictor 🧠
- Uses a trained Random Forest Classification model.
- Analyses industrial energy consumption parameters.
- Predicts three load categories:
  - Light_Load
  - Medium_Load
  - Maximum_Load
- Connects the frontend to the ML model through a FastAPI backend.

### 7. Executive Carbon Report
- Displays facility sustainability information.
- Highlights primary emission hotspots.
- Shows simulated reduction targets.
- Supports presentation view and copying report summaries.

## 🤖 Machine Learning Integration

The AI component uses the **Random Forest Classifier** trained on the UCI Steel Industry Energy Consumption dataset.

**Model Details:**
- Algorithm: Random Forest Classifier
- Dataset: UCI Steel Industry Energy Consumption Dataset
- Problem Type: Multi-class Classification
- Test Accuracy: 91.2%
- Prediction Classes: Light_Load, Medium_Load, Maximum_Load

The reported accuracy represents performance on the held-out test dataset and does not guarantee the same accuracy on real-world industrial data.

## 🛠️ Technology Stack

| Component | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Machine Learning | Python, Scikit-learn |
| Data Processing | Pandas |
| Model Storage | Joblib |
| Backend | FastAPI |
| API Server | Uvicorn |
| Data Visualization / ML Workflow | Orange Data Mining |
| Version Control | Git, GitHub |
| Frontend Hosting | Vercel |
| Backend Hosting | Render |

## 🏗️ System Architecture

1. User enters industrial energy consumption data through the CarbonIQ interface.
2. JavaScript sends prediction requests to the FastAPI backend.
3. FastAPI processes the input parameters.
4. The trained Random Forest model predicts the energy load category.
5. The prediction is returned to the frontend.
6. CarbonIQ displays the predicted result.

## 📂 Project Structure

```text
CarbonIQ-industrial-simulator/
│
├── index.html
├── style.css
├── script.js
├── README.md
│
└── backend/
    ├── app.py
    ├── train_model.py
    ├── requirements.txt
    ├── Steel_industry_data.csv
    └── carboniq_model.joblib
```

## ⚙️ Running the Project Locally

### Prerequisites
- Python
- Visual Studio Code
- Git
- A web browser

### Step 1: Clone the repository

```bash
git clone https://github.com/vaishali152007-svg/CarbonIQ-industrial-simulator.git
```

### Step 2: Open the project folder

```bash
cd CarbonIQ-industrial-simulator
```

### Step 3: Install backend dependencies

```bash
py -m pip install -r backend/requirements.txt
```

### Step 4: Start the FastAPI backend

```bash
py -m uvicorn backend.app:app --reload
```

### Step 5: Open the frontend

Open `index.html` using the VS Code Live Server extension.

The API documentation can be accessed at:

```text
http://127.0.0.1:8000/docs
```

## 🌐 Live Deployment

**Frontend (Vercel):**

https://carboniq-industrial-simulator.vercel.app

**Backend (Render):**

https://carboniq-industrial-simulator.onrender.com

**API Documentation:**

https://carboniq-industrial-simulator.onrender.com/docs

## 🧪 Testing & Validation

The integrated AI Predictor has been tested with different input combinations.

Observed prediction categories:
- Light_Load
- Medium_Load
- Maximum_Load

The live website has also been tested to verify communication between the Vercel frontend and Render backend.

## 🌱 Project Impact

CarbonIQ aims to support industrial sustainability by:

- Improving awareness of industrial energy consumption.
- Identifying major carbon emission sources.
- Supporting data-driven energy management.
- Exploring potential carbon reduction strategies.
- Using Machine Learning for industrial energy load classification.

## 🔮 Future Scope

- Real-time industrial energy monitoring.
- Integration with IoT-based energy sensors.
- More advanced emission forecasting.
- Historical prediction tracking.
- Enhanced industrial sustainability analytics.
- Integration with additional renewable energy datasets.

## 👩‍💻 Project Information

**Project Name:** CarbonIQ – Industrial Carbon Reduction & Decision Simulator

**Domain:** Artificial Intelligence, Machine Learning & Sustainability

**Project Type:** Web-Based Software Application

**Purpose:** To support industrial carbon footprint analysis and intelligent energy management.

---

*Built with the goal of making industrial sustainability smarter through Artificial Intelligence and Machine Learning.* 🌿
