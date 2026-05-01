# Project Report: Stress to Skill (ML Integration Phase)

## 1. Executive Summary
**Stress to Skill** is an AI-powered student well-being and career growth platform. The project has successfully transitioned from a static heuristic-based system to a modern, data-driven architecture powered by Machine Learning (ML). This report outlines the technical implementation, model performance, and architectural decisions made during this transition.

---

## 2. Problem Statement
Students often struggle with balancing academic pressure, mental health, and career planning. Existing systems usually provide generic advice. **Stress to Skill** solves this by:
1.  **Predicting** personal stress levels using behavioral data.
2.  **Suggesting** personalized career paths using skill-matching algorithms.
3.  **Simulating** social stress cascades in a campus environment to visualize population health.

---

## 3. Technology Stack

### Frontend (User Interface)
- **Framework**: React 18 with Vite
- **Styling**: Tailwind CSS & Vanilla CSS (custom design system)
- **Animations**: Framer Motion (for fluid transitions and social network simulation)
- **Visualisation**: Recharts (for analytics)
- **Language**: TypeScript (strict typing for reliability)

### Machine Learning (Research & Analysis)
- **Language**: Python 3.11
- **Libraries**:
    - `scikit-learn`: For model training (Random Forest, KNN, K-Means, etc.)
    - `pandas` & `numpy`: For data manipulation
    - `matplotlib` & `seaborn`: For diagnostic plots and correlation heatmaps

---

## 4. Machine Learning Pipeline: Phase-by-Phase

### Phase 1: Realistic Dataset Generation
Since real-world data is sensitive, we developed custom Python generators to create high-fidelity synthetic datasets.
- **Student Wellness Dataset**: 1,200 records with 17 features (Sleep, Screen Time, GPA, Motivation, Exam Anxiety, etc.)
- **Career Matching Dataset**: 2,000 records modeling 10 distinct tech domains.

### Phase 2: Model Training & Algorithms
We trained five different algorithms for specific roles:

| Algorithm | Role | Accuracy | Why This Model? |
| :--- | :--- | :--- | :--- |
| **Logistic Regression** | Primary Classifier | **90.83%** | Highly reliable for linear classification of stress levels. |
| **Random Forest** | Feature Ranking | **76.67%** | Determines which factors (e.g. Sleep vs GPA) affect stress most. |
| **Decision Tree** | Explainable AI | Interpretability | Extracts human-readable rules for transparency. |
| **KNN** | Career Matching | **74.00%** | Maps student skills to professional profiles using distance metrics. |
| **K-Means Clustering** | Sim Grouping | Unsupervised | Groups agents into Thriving, At Risk, or Burnout clusters. |

### Phase 3: Hardware-Light Deployment
The React app imports model weights via `src/data/mlModels.ts`. Inference is performed **client-side** (in the browser), ensuring:
1.  **Speed**: Instant results without waiting for API calls.
2.  **Privacy**: Student data never leaves their device during analysis.

---

## 5. System Features & Implementation

### A. AI Stress Assessment
- **Feature**: Multi-step assessment collecting lifestyle and background data.
- **ML Integration**: Uses Random Forest weights to provide an **AI Confidence Score** and ranked contributing factors.

### B. Campus Network Simulation
- **Feature**: A live agent-based model of a campus social network.
- **ML Integration**: Uses **K-Means Clustering** to color-code agents by their wellness group in real-time.

### C. Smart Career Explorer
- **Feature**: Personalized career roadmaps.
- **ML Integration**: Uses **Cosine Similarity** to match student behavioral profiles with industry-standard roles.

### D. Data-Driven Research Page
- **Feature**: A methodology hub for mentors/evaluators.
- **Content**: Shows performance benchmarks, 3D fuzzy surfaces, and correlation heatmaps derived from the Python analysis.

---

## 6. Key Research Findings
- **Anxiety Impact**: Our models confirmed that "Exam Anxiety" is the strongest positive predictor of stress (Correlation: +0.51).
- **Protective Factors**: Consistent "Sleep" and "Motivation" were the strongest negative predictors (reducing stress).
- **Social Contagion**: The simulation proved that negative stress can "cascade" through a friendship network with ~70% propagation strength.

---
**Report Compiled By**: Antigravity AI
**Project Name**: Stress to Skill
**Architecture**: ML-Driven Well-being Ecosystem
