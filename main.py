#!/usr/bin/env python3
"""
Universal Knowledge Distillation Framework
==========================================
Transform specialized knowledge into personalized learning experiences.

Author: Pranay M.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, IntPrompt
from rich.markdown import Markdown

console = Console()
MODEL = "llama3.2"

SYSTEM_PROMPT = """You are an expert knowledge distillation AI specializing in:
1. Transforming complex topics into accessible explanations
2. Creating personalized learning paths
3. Using analogies and metaphors effectively
4. Adapting content to different learning styles
5. Building progressive understanding from basics to advanced

Always make knowledge engaging, memorable, and actionable."""

def chat(prompt: str) -> str:
    try:
        response = ollama.chat(model=MODEL, messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {e}"

def get_multiline_input(prompt_text: str = "Enter text (type 'END' when done):") -> str:
    console.print(f"[dim]{prompt_text}[/dim]")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def display_result(title: str, content: str, style: str = "green"):
    console.print(Panel(Markdown(content), title=title, border_style=style))

MODULES = {
    1: "Concept Simplifier",
    2: "Learning Path Generator",
    3: "Analogy Creator",
    4: "Knowledge Assessor",
    5: "Flashcard Generator",
    6: "Interactive Quiz Builder",
    7: "Concept Map Creator",
    8: "Summary Generator",
    9: "ELI5 Explainer",
    10: "Domain Translator",
}

def concept_simplifier():
    console.print("[bold cyan]📚 Concept Simplifier[/bold cyan]\n")
    topic = Prompt.ask("[green]Complex topic[/green]")
    level = Prompt.ask("[green]Target level[/green]",
                      choices=["child", "teenager", "college", "professional", "expert"])
    
    prompt = f"""Simplify this concept:
Topic: {topic} | Target Level: {level}

Provide:
1. 🎯 CORE CONCEPT (one sentence)
2. 📖 SIMPLE EXPLANATION (3-5 paragraphs)
3. 🌟 KEY POINTS (bullet list)
4. 🔗 REAL-WORLD CONNECTIONS
5. ❓ COMMON MISCONCEPTIONS
6. 📊 VISUAL SUGGESTION (diagram description)
7. 🧠 MEMORY HOOKS (mnemonics, analogies)"""
    
    result = chat(prompt)
    display_result("📚 Simplified Concept", result, "blue")

def learning_path_generator():
    console.print("[bold cyan]🗺️ Learning Path Generator[/bold cyan]\n")
    goal = Prompt.ask("[green]Learning goal[/green]")
    current_level = Prompt.ask("[green]Current knowledge level[/green]",
                              choices=["beginner", "intermediate", "advanced"])
    timeframe = Prompt.ask("[green]Available time[/green]",
                          choices=["1-week", "1-month", "3-months", "6-months"])
    
    prompt = f"""Create a personalized learning path:
Goal: {goal} | Current Level: {current_level} | Time: {timeframe}

Provide:
1. 🎯 LEARNING OBJECTIVES
2. 📚 PREREQUISITES CHECK
3. 🗺️ LEARNING ROADMAP
   Phase 1: Foundation
   - Topics, resources, activities
   Phase 2: Core Skills
   - Topics, resources, activities
   Phase 3: Advanced Application
   - Topics, resources, activities
4. 📅 WEEKLY SCHEDULE
5. 📖 RECOMMENDED RESOURCES
6. 🏆 MILESTONES & CHECKPOINTS
7. 💡 TIPS FOR SUCCESS"""
    
    result = chat(prompt)
    display_result("🗺️ Learning Path", result, "green")

def analogy_creator():
    console.print("[bold cyan]🔗 Analogy Creator[/bold cyan]\n")
    concept = Prompt.ask("[green]Concept to explain[/green]")
    audience = Prompt.ask("[green]Audience background[/green]",
                         choices=["children", "students", "professionals", "general"])
    
    prompt = f"""Create powerful analogies for:
Concept: {concept} | Audience: {audience}

Provide:
1. 🌟 PRIMARY ANALOGY
   - The analogy
   - How it maps to the concept
   - Where it breaks down
   
2. 🔄 ALTERNATIVE ANALOGIES (3 more)
   
3. 📖 STORY-BASED EXPLANATION
   
4. 🎨 VISUAL METAPHOR
   
5. 🏠 EVERYDAY EXAMPLE
   
6. ⚠️ MISCONCEPTION WARNINGS"""
    
    result = chat(prompt)
    display_result("🔗 Analogies Created", result, "yellow")

def knowledge_assessor():
    console.print("[bold cyan]📊 Knowledge Assessor[/bold cyan]\n")
    topic = Prompt.ask("[green]Topic to assess[/green]")
    console.print("\n[yellow]Enter what you know about this topic:[/yellow]")
    knowledge = get_multiline_input()
    
    prompt = f"""Assess knowledge level:
Topic: {topic}
User's Knowledge: {knowledge}

Provide:
1. 📊 KNOWLEDGE LEVEL (1-10)
2. ✅ CONCEPTS UNDERSTOOD
3. ❌ KNOWLEDGE GAPS
4. 🎯 MISCONCEPTIONS DETECTED
5. 📈 RECOMMENDED NEXT STEPS
6. 📚 RESOURCES TO FILL GAPS"""
    
    result = chat(prompt)
    display_result("📊 Knowledge Assessment", result, "magenta")

def flashcard_generator():
    console.print("[bold cyan]🎴 Flashcard Generator[/bold cyan]\n")
    topic = Prompt.ask("[green]Topic for flashcards[/green]")
    count = Prompt.ask("[green]Number of cards[/green]", default="10")
    
    prompt = f"""Generate {count} flashcards for: {topic}

Format each card:
---
**Card N**
🔵 FRONT: [Question/Term]
🟢 BACK: [Answer/Definition]
💡 TIP: [Memory hook]
---

Include:
- Key concepts
- Important definitions
- Critical relationships
- Common applications"""
    
    result = chat(prompt)
    display_result("🎴 Flashcards", result, "cyan")

def quiz_builder():
    console.print("[bold cyan]❓ Interactive Quiz Builder[/bold cyan]\n")
    topic = Prompt.ask("[green]Quiz topic[/green]")
    difficulty = Prompt.ask("[green]Difficulty[/green]",
                          choices=["easy", "medium", "hard", "mixed"])
    
    prompt = f"""Build a quiz on: {topic}
Difficulty: {difficulty}

Generate 10 questions:
1. 5 Multiple Choice
2. 3 True/False
3. 2 Short Answer

For each question provide:
- Question
- Options (if applicable)
- Correct answer
- Explanation
- Concept tested"""
    
    result = chat(prompt)
    display_result("❓ Quiz Generated", result, "blue")

def concept_map_creator():
    console.print("[bold cyan]🗺️ Concept Map Creator[/bold cyan]\n")
    topic = Prompt.ask("[green]Central topic[/green]")
    depth = Prompt.ask("[green]Depth level[/green]", choices=["basic", "intermediate", "comprehensive"])
    
    prompt = f"""Create a concept map for: {topic}
Depth: {depth}

Provide:
1. 🎯 CENTRAL CONCEPT
2. 📊 PRIMARY BRANCHES (main subtopics)
3. 🔗 SECONDARY BRANCHES (sub-subtopics)
4. ↔️ CROSS-CONNECTIONS (relationships)
5. 🏷️ KEY TERMS
6. 📝 TEXT REPRESENTATION
   Topic
   ├── Branch 1
   │   ├── Sub 1.1
   │   └── Sub 1.2
   └── Branch 2
7. 💡 LEARNING SEQUENCE (order to study)"""
    
    result = chat(prompt)
    display_result("🗺️ Concept Map", result, "green")

def summary_generator():
    console.print("[bold cyan]📄 Summary Generator[/bold cyan]\n")
    console.print("\n[yellow]Enter content to summarize:[/yellow]")
    content = get_multiline_input()
    format_type = Prompt.ask("[green]Summary format[/green]",
                            choices=["bullet", "narrative", "outline", "visual"])
    
    prompt = f"""Summarize this content:
{content}

Format: {format_type}

Provide:
1. 📌 KEY TAKEAWAYS (top 5)
2. 📄 SUMMARY ({format_type} format)
3. 🎯 MAIN ARGUMENT/THESIS
4. 📊 SUPPORTING POINTS
5. ❓ QUESTIONS RAISED
6. 🔗 CONNECTIONS TO MAKE"""
    
    result = chat(prompt)
    display_result("📄 Summary", result, "yellow")

def eli5_explainer():
    console.print("[bold cyan]👶 ELI5 Explainer[/bold cyan]\n")
    topic = Prompt.ask("[green]Topic to explain like I'm 5[/green]")
    
    prompt = f"""Explain Like I'm 5: {topic}

Rules:
- Use simple words only
- Short sentences
- Fun examples from a child's world
- No jargon at all

Provide:
1. 🎈 SUPER SIMPLE EXPLANATION
2. 🎨 FUN ANALOGY
3. 🏠 EVERYDAY EXAMPLE
4. ❓ KID'S FOLLOW-UP QUESTIONS (and answers)
5. 🎮 ACTIVITY TO UNDERSTAND BETTER"""
    
    result = chat(prompt)
    display_result("👶 ELI5 Explanation", result, "magenta")

def domain_translator():
    console.print("[bold cyan]🌐 Domain Translator[/bold cyan]\n")
    concept = Prompt.ask("[green]Concept to translate[/green]")
    source_domain = Prompt.ask("[green]Source domain[/green]")
    target_domain = Prompt.ask("[green]Target domain[/green]")
    
    prompt = f"""Translate concept across domains:
Concept: {concept}
From: {source_domain} → To: {target_domain}

Provide:
1. 📖 ORIGINAL CONCEPT ({source_domain})
2. 🔄 TRANSLATED CONCEPT ({target_domain})
3. 🔗 MAPPING TABLE
   | {source_domain} | {target_domain} |
   |-----------------|-----------------|
4. ⚠️ TRANSLATION LIMITATIONS
5. 💡 NEW INSIGHTS FROM TRANSLATION
6. 🎯 APPLICATIONS IN {target_domain}"""
    
    result = chat(prompt)
    display_result("🌐 Domain Translation", result, "cyan")

def main():
    banner = """
╔═══════════════════════════════════════════════════════════════════╗
║     📚 UNIVERSAL KNOWLEDGE DISTILLATION FRAMEWORK                 ║
║     Powered by Llama AI | Author: Pranay M.                       ║
╚═══════════════════════════════════════════════════════════════════╝
    """
    console.print(Panel(banner, style="bold blue"))
    
    module_funcs = [None, concept_simplifier, learning_path_generator, analogy_creator,
                   knowledge_assessor, flashcard_generator, quiz_builder, concept_map_creator,
                   summary_generator, eli5_explainer, domain_translator]
    
    while True:
        table = Table(title="📖 Knowledge Distillation Modules")
        table.add_column("#", style="cyan", width=4)
        table.add_column("Module", style="green")
        for i, name in MODULES.items():
            table.add_row(str(i), name)
        console.print(table)
        console.print("\n[dim]Enter 0 to exit[/dim]")
        
        try:
            choice = IntPrompt.ask("\n[bold cyan]Select module[/bold cyan]", default=0)
            if choice == 0:
                console.print("\n[green]Keep learning![/green]")
                break
            if 1 <= choice <= 10:
                module_funcs[choice]()
            else:
                console.print("[red]Invalid selection.[/red]")
        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    main()
