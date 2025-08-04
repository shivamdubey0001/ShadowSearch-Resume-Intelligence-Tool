#!/usr/bin/env python3
"""
ShadowSearch CLI - Resume Intelligence Tool
"""
import sys
from rich.console import Console
from rich.panel import Panel
from utils import read_text_file, save_report
from resume_parser import parse_resume
from skill_inferer import infer_skills
from jd_analyzer import analyze_jd
from sentiment_checker import check_confidence

# Setup Rich for pretty CLI output
console = Console()

def main():
    """Main CLI Runner"""
    try:
        # Step 1: Welcome User
        console.print(Panel.fit("🔍 [bold cyan]ShadowSearch Resume Analyzer[/]", border_style="blue"))
        console.print("Analyze resumes for skills, missing keywords, and confidence level.\n")

        # Step 2: Ask for Resume Input (File or Text)
        resume_input = input("📝 Paste resume text or file path (e.g., 'resume.txt'): ").strip()

        # Check if user gave a file path
        if resume_input.endswith('.txt'):
            resume_text = read_text_file(resume_input)
        else:
            resume_text = resume_input  # Treat as direct text

        # Step 3: Ask for Job Description (Optional)
        jd_input = input("📋 Job Description (file or text, press Enter to skip): ").strip()
        jd_text = read_text_file(jd_input) if jd_input.endswith('.txt') else jd_input if jd_input else None

        # Step 4: Analyze Resume!
        console.print("\n🛠️ Analyzing resume...", style="bold yellow")

        # --- Core Logic ---
        parsed_resume = parse_resume(resume_text)  # Clean and extract keywords
        skills = infer_skills(parsed_resume)       # Find hidden skills
        confidence = check_confidence(resume_text)  # Check word sentiment

        # Compare with JD if provided
        missing_skills = analyze_jd(jd_text, skills) if jd_text else []

        # Step 5: Show Results
        console.print(Panel.fit("[bold green]✅ Analysis Complete![/]", border_style="green"))

        # Pretty-print results
        console.print(f"📌 [bold]Inferred Skills:[/] {', '.join(skills)}")
        if missing_skills:
            console.print(f"📌 [bold red]Missing Skills:[/] {', '.join(missing_skills)}")
        console.print(f"📌 [bold]Confidence Level:[/] {confidence}/100")

        # Step 6: Save Report
        report = {
            "skills": skills,
            "missing_skills": missing_skills,
            "confidence": confidence
        }
        save_report(report, "shadowsearch_report.txt")
        console.print(f"\n📄 Report saved to [bold]shadowsearch_report.txt[/]")

    except Exception as e:
        console.print(f"[bold red]🚨 Error:[/] {e}", style="red")
        sys.exit(1)

if __name__ == "__main__":
    main()