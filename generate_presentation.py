
import sys
from pptx import Presentation
import os

def replace_text(shape, old_text, new_text):
    if shape.has_text_frame:
        for paragraph in shape.text_frame.paragraphs:
            for run in paragraph.runs:
                if old_text in run.text:
                    run.text = run.text.replace(old_text, new_text)

def set_text(shape, new_text):
    if shape.has_text_frame:
        shape.text_frame.clear()
        p = shape.text_frame.paragraphs[0]
        p.text = new_text

def main():
    template_path = 'Mini_Project_Synopsis_Template student (1).pptx'
    output_path = 'Stress_to_Skill_Synopsis_Presentation.pptx'
    
    if not os.path.exists(template_path):
        print(f"Error: Template {template_path} not found.")
        return

    prs = Presentation(template_path)

    # PAGE 1: TITLE
    slide1 = prs.slides[0]
    for shape in slide1.shapes:
        if shape.has_text_frame:
            text = shape.text.upper()
            if 'PROJECT TITLE' in text:
                set_text(shape, "STRESS TO SKILL")
            elif 'YOUR PROJECT' in text:
                set_text(shape, "An AI-Driven Ecosystem for Wellness")
            elif 'TITLE GOES HERE' in text:
                set_text(shape, "and Career Path Optimization")
            elif 'STUDENT NAME 1' in shape.text:
                set_text(shape, "Team Members: [Ready for Individual Names]")

    # PAGE 3: ABSTRACT
    slide3 = prs.slides[2]
    # Finding the main content box (usually the largest one or containing 'Replace this text')
    for shape in slide3.shapes:
        if shape.has_text_frame and 'Replace this text' in shape.text:
            abstract_text = (
                "Stress to Skill is an innovative ecosystem addressing student burnout and career indecision. "
                "It features a Multi-Agent AI Simulation for social contagion modeling, the Aura Sentinel "
                "AI companion for biometric-style wellness HUDs, and granular Career Explorer roadmaps. "
                "By transforming academic pressure into actionable growth, the platform provides a "
                "unique bio-social-technical solution for university mental health."
            )
            set_text(shape, abstract_text)

    # PAGE 4: PROBLEM STATEMENT (Agenda 02)
    slide4 = prs.slides[3]
    for shape in slide4.shapes:
        if shape.has_text_frame and 'problem' in shape.text.lower():
            if 'statement' not in shape.text.lower(): # Avoid the header
                problem_text = (
                    "• Students face a 'Burnout-Indecision' cycle where academic pressure spreads via social contagion.\n"
                    "• Traditional guidance lacks granularity for modern tech stacks, causing 'Analysis Paralysis'.\n"
                    "• Social media FOMO and placement anxiety degrade peer resilience.\n"
                    "• Wellness tools often feel clinical and fail to visualize invisible stress trends."
                )
                set_text(shape, problem_text)

    # PAGE 5: OBJECTIVES & SCOPE (Agenda 03)
    slide5 = prs.slides[4]
    for shape in slide5.shapes:
        if shape.has_text_frame and 'objective' in shape.text.lower():
             obj_text = (
                "Objectives:\n"
                "• Design a Multi-Agent Simulation Engine to predict stress propagation.\n"
                "• Create 'Aura Sentinel' AI for interactive wellness grounding.\n"
                "• Develop multi-tiered Career Roadmaps (Foundation-Core-Mastery).\n"
                "• Visualize Population Analytics to make social contagion visible."
             )
             set_text(shape, obj_text)
        elif shape.has_text_frame and 'scope' in shape.text.lower():
             scope_text = (
                "Scope:\n"
                "• Real-time social network simulations for 100+ agents.\n"
                "• HUD-based animations for stress visualization.\n"
                "• Curated skill trees for 10+ technology domains."
             )
             set_text(shape, scope_text)

    # PAGE 6: PROPOSED SYSTEM (Agenda 04)
    slide6 = prs.slides[5]
    for shape in slide6.shapes:
        if shape.has_text_frame and 'solution' in shape.text.lower():
            sys_text = (
                "1. Multi-Agent Simulation (MAS): Models student agents with internal states (Stress, Mood, Energy).\n"
                "2. Aura Sentinel (HUD Interface): A sentient-style AI companion with biometric HUDs for user focus.\n"
                "3. Resistance Algorithm: Calculates how campus 'events' ripple through the social student network.\n"
                "4. Dynamic Roadmaps: Automatically adjusted learning paths based on industry trends."
            )
            set_text(shape, sys_text)

    # PAGE 7: METHODOLOGY (Agenda 05)
    slide7 = prs.slides[6]
    for shape in slide7.shapes:
         if shape.has_text_frame and 'methodology' in shape.text.lower():
             if 'header' not in shape.text.lower():
                meth_text = (
                    "• Requirement Analysis: Researching student psychology and skill trees.\n"
                    "• UML Design: Formalizing Agent-Event relationships and DFDs.\n"
                    "• Development: Utilizing React for performance and Framer Motion for AI physics.\n"
                    "• Validation: Testing simulations against historical academic stress peaks."
                )
                set_text(shape, meth_text)

    # PAGE 8: TOOLS & TECHNOLOGY (Agenda 06)
    slide8 = prs.slides[7]
    for shape in slide8.shapes:
        if shape.has_text_frame:
            if 'Programming Language' in shape.text:
                pass # The title usually
            elif 'Python / Java / JavaScript' in shape.text:
                set_text(shape, "TypeScript / ES6+\nNode.js (for runtime)")
            elif 'HTML5, CSS3, Bootstrap' in shape.text:
                set_text(shape, "React 18, Vite\nTailwind CSS, Framer Motion")
            elif 'Flask / Django / Spring Boot' in shape.text:
                set_text(shape, "Aura Simulation Kernel\nRadix UI / Shadcn UI")
            elif 'MySQL / PostgreSQL' in shape.text:
                set_text(shape, "Local Agent-State DB\nJSON Schema tracking")
            elif 'VS Code / Eclipse / IntelliJ' in shape.text:
                set_text(shape, "VS Code\nGitHub, npm")
            elif 'Figma (UI Design)' in shape.text:
                set_text(shape, "Figma, Recharts\nMermaid.js for UML")

    # PAGE 9: EXPECTED OUTCOMES (Agenda 07)
    slide9 = prs.slides[8]
    for shape in slide9.shapes:
        if shape.has_text_frame and 'outcome' in shape.text.lower():
            out_text = (
                "• Stress Visibility: Heat-maps identifying high-risk social nodes.\n"
                "• Career Clarity: Step-by-step roadmaps reducing cognitive load.\n"
                "• Increased Engagement: Interactive AI companion improving wellness adoption.\n"
                "• Resilience Training: Students learn to manage stress via simulation observation."
            )
            set_text(shape, out_text)

    # Save
    prs.save(output_path)
    print(f"Presentation saved to {output_path}")

if __name__ == "__main__":
    main()
