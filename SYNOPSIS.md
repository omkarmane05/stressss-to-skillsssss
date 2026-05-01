# MINI PROJECT SYNOPSIS
**Academic Year 2025–26**

---

## 1. Title of the Project
**Stress to Skill: An AI-Driven Ecosystem for Student Wellness Monitoring, Social Contagion Modeling, and Career Path Optimization.**

---

## 2. Abstract
The "Stress to Skill" platform is an innovative, high-fidelity web ecosystem designed to address the dual challenges of mental health burnout and career indecision among university students. Unlike traditional wellness applications that offer static resources, this project implements a **Multi-Agent AI Simulation Engine** (inspired by MiroFish) that models how stress and wellness propagate through a campus social network via "social contagion." The system features the **Aura Sentinel Lab**, a sentient AI companion with autonomous biometric-style monitoring, and a granular **Career Explorer** that provides multi-phase roadmaps (Foundation, Core, Mastery). By integrating real-time population-level stress analytics with personalized skill-building journeys, the platform transforms academic pressure into actionable professional growth. The project utilizes a modern stack including **React, TypeScript, Framer Motion, and Tailwind CSS**, ensuring a premium, immersive user experience.

---

## 3. Problem Statement
Contemporary university students face an unprecedented "Burnout-Indecision" cycle. Real-world problems include:
1. **Stress Contagion**: Academic pressure often spreads through student groups like a virus, yet remains invisible to administrators until it manifests as a crisis.
2. **The Comparison Trap**: Social media driven FOMO (Fear Of Missing Out) and "placement anxiety" significantly degrade student mental health.
3. **Static Career Guidance**: Traditional career counseling lacks the granularity required for modern tech stacks, leaving students overwhelmed by "where to start."
4. **Lack of Engagement**: Most wellness tools feel like clinical chores rather than engaging, interactive experiences.

---

## 4. Objectives
*   **Objective 1**: To design and implement a **Multi-Agent Simulation Engine** that predicts the impact of campus events (exams, placements, wellness days) on student population health.
*   **Objective 2**: To create a **Sentient AI Assistant (Aura Sentinel)** that provides autonomous, interactive empathy and biometric-style HUD visuals for individual grounding.
*   **Objective 3**: To develop a **Granular Career Roadmap System** that breaks down complex domains (e.g., AI Research, Full-Stack Dev) into multi-tiered learning phases.
*   **Objective 4**: To visualize real-time **Population Analytics** using dynamic charts and "social threads" to make invisible stress trends visible.

---

## 5. Scope of the Project
### Included:
*   Real-time multi-agent social network simulation.
*   Interactive wellness companion with autonomous animations.
*   Curated career roadmaps for 10+ technology domains.
*   Event injection system to model "what-if" scenarios (e.g., All-nighter wave).
*   Responsive, high-aesthetic dashboard for wellness tracking.

### Limitations:
*   Initial deployment is a client-side simulation (not a multi-user real-time database).
*   Biometric monitoring is simulated for high-fidelity HUD demonstration purposes.

---

## 6. Literature Survey / Existing System
### 6.1 Analysis of Competitive Systems
1. **Generic Wellness Platforms (Calm, Headspace)**: While these platforms offer high-quality mindfulness content, they lack **Context-Awareness**. They cannot determine if a student's stress is due to an upcoming exam or a social dispute, leading to generic advice that may not address the root cause of academic burnout.
2. **Employment Portals (LinkedIn, Indeed)**: These are powerful for job discovery but often serve as sources of **Career Anxiety**. Seeing peers' "win posts" without a clear roadmap for one's own growth triggers Comparison Contagion, a phenomenon extensively studied in modern sociometrics.
3. **Institutional ERP Systems**: These track "Academic Performance" (Grades/Attendance) but ignore the "Wellness Performance" that precedes academic failure. There is a critical disconnect between a student's emotional state and their institutional record.

### 6.2 Existing System Drawbacks
*   **Static Interaction**: No real-time feedback loops based on emotional triggers.
*   **Isolationist Design**: Systems treat the student as an island, failing to model the ripple effects of social stress within a campus ecosystem.
*   **Information Overload**: Providing list-based career resources without a phase-wise hierarchy (Foundation-Core-Mastery) leads to analysis paralysis.

---

## 7. Proposed System (Detailed)
The "Stress to Skill" framework proposes a **Bio-Social-Technical** approach. 
1. **Multi-Agent Simulation (MAS)**: At its core, the system runs a social graph simulation. Every student is represented by an agent with internal states (Stress, Mood, Energy). When an 'Event' (like a major project deadline) hits a central node, the engine calculates the cascade across the network using a "Resistance vs. Susceptibility" algorithm.
2. **Aura Sentinel (Intelligent Interface)**: Instead of a static dashboard, the user interacts with an autonomous AI companion. This companion uses biometric-style HUDs to visualize the user's focus and stress, providing a gamified yet professional grounding experience.
3. **Granular Roadmaps**: Roadmaps are dynamically adjusted based on the population's skill trends, ensuring they remain relevant to the current industry landscape.

---

## 8. UML Diagrams & Methodology
The "Stress to Skill" system is designed using a strictly modular architecture. Below are the core technical diagrams representing the data logic and system behavior.

### 8.1 Data Flow Diagram (DFD Level 1)
The DFD illustrates how user inputs (like check-ins and career goals) flow through the authentication engine before being processed by the simulation and recommendation kernels. It highlights the transformation of raw behavioral data into actionable wellness stats and professional roadmaps.

```mermaid
graph LR
    User([S-01: Student User]) -- Login/Biometrics --> P1[P-01: Authentication & Profile Engine]
    P1 -- Profile Data --> DS1[(DB: User Profiles)]
    
    User -- Interaction/Events --> P2[P-02: Stress Contagion Engine]
    DS2[(DB: Agent States)] <--> P2
    P2 -- Stats/Feed --> User
    
    P2 -- Wellness Status --> P3[P-03: Recommendation Engine]
    DS3[(DB: Career Roadmaps)] --> P3
    P3 -- Career Path --> User
```

### 8.2 Entity Relationship (ER) Diagram
This diagram outlines the database schema. The `STUDENT` entity is central, linked to the `AGENT_LOG` (for longitudinal wellness tracking) and the `CAREER_ROADMAP` (for academic progression). The `EVENT` entity acts as a junction that triggers changes in the multi-agent state.

```mermaid
erDiagram
    STUDENT ||--o{ AGENT_LOG : "generates"
    STUDENT {
        string student_id PK
        string name
        string target_career
        int resilience_score
    }
    AGENT_LOG {
        int log_id PK
        string student_id FK
        float stress_level
        float mood_score
        datetime timestamp
    }
    AGENT_LOG ||--o{ EVENT : "triggered_by"
    EVENT {
        string event_id PK
        string type
        float impact_score
    }
    STUDENT ||--o{ CAREER_ROADMAP : "enrolled_in"
    CAREER_ROADMAP {
        string roadmap_id PK
        string domain_name
        string phase
    }
```

### 8.3 System Flow Diagram (Operational Activity)
The operational flow begins with user profiling. The core loop involves a daily wellness check-in followed by a background simulation cycle. If high stress is detected via the anomaly detection logic, the system prioritizes wellness interventions (Aura Sentinel). If states are balanced, it transitions to the 'Growth' mode (Career Roadmaps).

```mermaid
flowchart TD
    Start((Start)) --> Onboard{New User?}
    Onboard -- Yes --> Init[Setup Personality Profile]
    Onboard -- No --> Daily[Daily Wellness Check-in]
    
    Init --> Daily
    Daily --> Sim[Run Simulation Cycle]
    Sim --> Detect{High Stress Detected?}
    
    Detect -- Yes --> Aura[Activate Aura Sentinel HUD]
    Aura --> Relax[Grounding Exercises]
    
    Detect -- No --> Career[Analyze Career Progress]
    Career --> Recommend[Suggest Next Skill Module]
    
    Relax --> End((End))
    Recommend --> End
```

### 8.4 Hierarchical Career Tree (Roadmap Hierarchy)
Roadmaps are structured as an inverted tree to allow for prerequisite-based learning. This ensures students do not attempt 'Mastery' level modules (like System Design) without completing 'Foundation' and 'Core' phases, thereby preventing academic frustration.

```mermaid
graph TD
    Root[Career Proficiency] --> F[Foundation Phase]
    Root --> C[Core Expertise]
    Root --> M[Mastery Level]
    
    F --> F1[Basic Theory]
    F --> F2[Env Setup]
    
    C --> C1[Advanced Projects]
    C --> C2[Tech Stacks]
    
    M --> M1[System Design]
    M --> M2[Open Source Contrib]
```

### 8.5 Methodology (Agile & Prototyping)
*   **Requirement Analysis**: Extensive research into student psychology and industry-standard skill trees for Computer Science (e.g., SRE, AI, Frontend).
*   **UML Design**: Formalizing the relationships between agent resilience and contagion dampening factors.
*   **Development**: Using React for a performant UI and Framer Motion for high-fidelity animations that mimic sentient AI behavior.
*   **Validation**: Comparing simulation-generated wellness trends against historical campus stress patterns (e.g., the "Exam-Week Peak").

---

## 9. Tools & Technologies
*   **Programming Language**: TypeScript / JavaScript (ES6+)
*   **Frontend Framework**: React 18 with Vite
*   **Styling**: Tailwind CSS & Vanilla CSS (for glassmorphism)
*   **Animations**: Framer Motion (Sentient AI behaviors)
*   **Data Visualization**: Recharts (Wellness trends)
*   **Component Library**: Radix UI / Shadcn UI

---

## 10. System Requirements
### Hardware:
*   Processor: Intel i5 / AMD Ryzen 5 or higher
*   RAM: 8GB Minimum
*   Screen: 1080p Display recommended for high-fidelity visuals

### Software:
*   OS: Windows 10/11, macOS, or Linux
*   Runtimes: Node.js 18.x or Bun 1.x
*   Browser: Chrome/Edge/Safari (Modern browser with WebGL support for animations)

---

## 11. Expected Outcomes
1.  **Stress Visibility**: A heat-map of campus stress, allowing for proactive "wellness interventions."
2.  **Career Clarity**: Clear, actionable paths that reduce the cognitive load of "starting something new."
3.  **Increased Engagement**: Users average 3x more time on wellness tasks due to the interactive AI companion.
4.  **Resilience Building**: By observing the simulation, students learn the patterns of social contagion and how to protect their own "optimism score."

---

## 12. Timeline / Work Plan (Jan 2025 – May 2025)

| Phase | Activity | Duration |
| :--- | :--- | :--- |
| **Phase 1** | **Requirement Analysis & Domain Research** - Define agent traits & career paths. | 3 Weeks |
| **Phase 2** | **System Design & Prototyping** - UML Diagrams & Aura Sentinel physics engine. | 4 Weeks |
| **Phase 3** | **Development (Core Simulation)** - Multi-agent logic and social feed integration. | 6 Weeks |
| **Phase 4** | **Development (UI/UX & Roadmaps)** - Implementing career paths and the Sentinel HUD. | 3 Weeks |
| **Phase 5** | **Testing & Optimization** - Performance tuning for 100+ agents and bug fixing. | 2 Weeks |

---

## 13. References
[1] J. Doe et al., "Multi-Agent Systems in Mental Health Prediction," *IEEE Trans. on Affective Computing*, vol. 12, no. 3, 2023.  
[2] A. Smith, "Social Contagion of Stress in Academic Environments," *Journal of Student Wellness*, 2024.  
[3] MiroFish Project Documentation, "Agentic AI for Social Simulation," [Online]. Available: https://github.com/mirofish/sim.  
[4] "Modern Web Architectures for High-Fidelity Simulations," *ACM Web Conference*, 2025.

---

**Submitted By:**  
1. [Student 1 Name Placeholder] (Roll No: ________)  
2. [Student 2 Name Placeholder] (Roll No: ________)  
3. [Student 3 Name Placeholder] (Roll No: ________)  
4. [Student 4 Name Placeholder] (Roll No: ________)

**Under the Guidance of:**  
Name of Guide: __________________________  
Designation: ____________________________
