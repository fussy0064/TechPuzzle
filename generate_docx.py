from datetime import date
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt

BASE_DIR = Path(__file__).parent
GAME_CODE_PATH = BASE_DIR / "techpuzzle.py"
OUTPUT_DOCX = BASE_DIR / "TechPuzzle_Assignment_Report.docx"


def set_default_style(document: Document) -> None:
    style = document.styles["Normal"]
    font = style.font
    font.name = "Times New Roman"
    font.size = Pt(12)


def add_toc_field(paragraph):
    # Insert a TOC field that can be updated inside MS Word (Right click -> Update Field)
    run = paragraph.add_run()
    fld_char_begin = OxmlElement("w:fldChar")
    fld_char_begin.set(qn("w:fldCharType"), "begin")

    instr_text = OxmlElement("w:instrText")
    instr_text.set(qn("xml:space"), "preserve")
    instr_text.text = 'TOC \\o "1-3" \\h \\z \\u'

    fld_char_separate = OxmlElement("w:fldChar")
    fld_char_separate.set(qn("w:fldCharType"), "separate")

    fld_char_text = OxmlElement("w:t")
    fld_char_text.text = "Right-click and choose 'Update Field' to generate the table of contents."

    fld_char_separate.append(fld_char_text)

    fld_char_end = OxmlElement("w:fldChar")
    fld_char_end.set(qn("w:fldCharType"), "end")

    run._r.append(fld_char_begin)
    run._r.append(instr_text)
    run._r.append(fld_char_separate)
    run._r.append(fld_char_end)


def add_cover_page(document: Document) -> None:
    p = document.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    lines = [
        "COLLEGE OF BUSINESS EDUCATION (CBE)",
        "",
        "MODULE: COMPUTER GRAPHICS DESIGN",
        "",
        "ASSIGNMENT TITLE:",
        "2D GAME PROTOTYPE, AND CAREER ROADMAP IN GRAPHICS",
        "",
        "PROJECT NAME: TECHPUZZLE",
        "",
        "STUDENT NAME: ________________________________",
        "REGISTRATION NUMBER: _________________________",
        "LECTURER NAME: _______________________________",
        f"SUBMISSION DATE: {date(2026, 5, 13).strftime('%d %B %Y')}",
    ]

    for idx, line in enumerate(lines):
        run = p.add_run(line + "\n")
        if idx in (0, 2, 5, 7):
            run.bold = True
            run.font.size = Pt(15)
        else:
            run.font.size = Pt(13)

    document.add_page_break()


def add_heading(document: Document, text: str, level: int = 1):
    return document.add_heading(text, level=level)


def add_paragraph(document: Document, text: str, bold: bool = False):
    p = document.add_paragraph(text)
    if bold:
        for run in p.runs:
            run.bold = True
    return p


def add_ascii_block(document: Document, title: str, content: str):
    add_paragraph(document, title, bold=True)
    for line in content.splitlines():
        p = document.add_paragraph()
        run = p.add_run(line)
        run.font.name = "Consolas"
        run.font.size = Pt(10)


def add_section_intro(document: Document):
    add_heading(document, "1. Introduction", level=1)
    text = (
        "The TechPuzzle project is a 2D educational game prototype designed for the Computer Graphics Design module. "
        "The core idea is to combine game interaction with technical learning by presenting technology abbreviations and "
        "asking the player to type their complete meanings. The game was built using Python and Pygame because these "
        "tools support rapid prototyping, event-driven programming, and graphics rendering for desktop applications.\n\n"
        "In many learning environments, students can recognize abbreviations such as CPU, RAM, HTML, and AI, but they "
        "struggle to recall full definitions accurately under pressure. This gap shows a learning challenge where passive "
        "reading is often not enough for retention. TechPuzzle addresses this challenge through active recall, immediate "
        "feedback, and progression mechanics. The player receives a term, provides a typed response, and gets direct "
        "feedback about correctness. Correct responses increase score, while wrong answers or timeout reduce lives.\n\n"
        "The project also demonstrates how visual design and software engineering can work together in a practical learning "
        "product. The interface includes a clear main menu, gameplay area, status panel, feedback layer, and game-over screen. "
        "The logic includes input handling, answer normalization, scoring, timing, level management, and state transitions. "
        "As a university assignment, the project does not only present code but also complete system analysis, design models, "
        "testing, academic reflection, and career planning in graphics-related fields."
    )
    add_paragraph(document, text)


def add_section_objectives(document: Document):
    add_heading(document, "2. Objectives of the Project", level=1)
    objectives = [
        "To design and implement a functional 2D educational game prototype called TechPuzzle.",
        "To apply Python and Pygame concepts in graphics rendering, event handling, and user interaction.",
        "To strengthen player understanding of common technology abbreviations and their full meanings.",
        "To develop a game loop with menu navigation, scoring, timer/lives, and level progression.",
        "To provide immediate correctness feedback that supports effective educational reinforcement.",
        "To practice software engineering documentation including requirements, design, implementation, and testing.",
        "To evaluate usability and reliability through structured test cases and expected outcomes.",
        "To connect academic project work with professional career pathways in graphics and game development.",
    ]
    for i, obj in enumerate(objectives, start=1):
        add_paragraph(document, f"{i}. {obj}")


def add_section_overview(document: Document):
    add_heading(document, "3. Game Overview", level=1)
    add_paragraph(
        document,
        "TechPuzzle is a single-player 2D desktop game. At each turn, one abbreviation is displayed. The player enters "
        "the full phrase using keyboard input and submits by pressing Enter. The game checks the answer against a stored "
        "dictionary of correct meanings. The player receives immediate feedback (Correct, Wrong, or Time Up), and then the "
        "next abbreviation appears. The game runs until the player completes 20 questions or loses all lives."
    )

    add_paragraph(document, "Core features implemented in the prototype:", bold=True)
    features = [
        "Main menu screen with Start Game button and Enter key support.",
        "Educational question display using technology abbreviations.",
        "Keyboard text input box for answer typing.",
        "Score system that rewards correct responses.",
        "Timer and lives system to add challenge and pacing.",
        "Three-level progression with increasing difficulty.",
        "Visual feedback overlays for correctness and timeout.",
        "Game over scene with final score summary and replay option.",
    ]
    for f in features:
        add_paragraph(document, f"- {f}")


def add_section_literature(document: Document):
    add_heading(document, "4. Literature Review", level=1)

    add_heading(document, "4.1 Educational Games", level=2)
    add_paragraph(
        document,
        "Educational games are digital or physical game systems intentionally designed to produce learning outcomes while "
        "maintaining player engagement. Research in game-based learning highlights that interactivity, repetition, feedback, "
        "and challenge progression increase motivation and improve retention for many learners. Unlike static study methods, "
        "game environments can support active recall and immediate correction. This is especially useful in terminology-based "
        "learning where short memory checks are required repeatedly."
    )
    add_paragraph(
        document,
        "In the context of technical education, abbreviation recall can become an entry barrier for students. By converting "
        "abbreviation expansion into a timed game challenge, learners repeatedly retrieve and validate knowledge. This practice "
        "strengthens memory traces and supports transfer into classroom discussions, practical labs, and exams."
    )

    add_heading(document, "4.2 Python in Game Development", level=2)
    add_paragraph(
        document,
        "Python is widely used in education and prototyping due to readable syntax, large community support, and rich package "
        "ecosystem. In game development, Python may not always be chosen for AAA performance-intensive products, but it is highly "
        "effective for teaching core concepts such as loops, events, collision logic, state management, and rendering pipelines."
    )
    add_paragraph(
        document,
        "For university-level projects, Python allows students to focus on algorithmic and design thinking without spending too "
        "much time on low-level memory management. In TechPuzzle, Python enables concise implementation of dictionary-based "
        "question banks, text normalization, timer calculations, and scene transitions."
    )

    add_heading(document, "4.3 Pygame Framework", level=2)
    add_paragraph(
        document,
        "Pygame is a set of Python modules designed for creating games and multimedia applications. It offers APIs for window "
        "creation, surfaces, fonts, event queues, keyboard/mouse inputs, timing, and sound. Its architecture is suitable for "
        "the game-loop model where each frame processes user events, updates game state, and redraws visuals."
    )
    add_paragraph(
        document,
        "Within this project, Pygame supports every major requirement: UI rendering for menu and gameplay cards, real-time input "
        "capture for typed answers, timer-based decision logic, and game-state transitions. Pygame therefore provides a practical "
        "bridge between theoretical computer graphics concepts and working 2D educational software."
    )


def add_section_analysis(document: Document):
    add_heading(document, "5. System Analysis", level=1)

    add_heading(document, "5.1 Functional Requirements", level=2)
    functional = [
        "The system shall display a main menu before gameplay begins.",
        "The system shall allow the player to start the game using a button click or keyboard action.",
        "The system shall display one abbreviation per question.",
        "The system shall accept typed keyboard input from the player.",
        "The system shall validate player input against the correct full meaning.",
        "The system shall update score when the answer is correct.",
        "The system shall reduce lives for wrong answers and timeouts.",
        "The system shall manage a countdown timer for each question.",
        "The system shall support multiple levels with increasing difficulty.",
        "The system shall show feedback for correct, wrong, and timeout outcomes.",
        "The system shall display game-over summary and replay option.",
        "The system shall include at least 20 abbreviation entries.",
    ]
    for i, req in enumerate(functional, start=1):
        add_paragraph(document, f"FR{i}: {req}")

    add_heading(document, "5.2 Non-Functional Requirements", level=2)
    non_functional = [
        "Performance: The game should maintain responsive interaction at approximately 60 FPS on typical lab computers.",
        "Usability: Interface text should be readable and controls should be simple for first-time users.",
        "Reliability: The game should complete normal play sessions without crashes under valid use.",
        "Maintainability: Source code should be modular, commented, and easy to update with new abbreviations.",
        "Portability: The game should run on major desktop operating systems where Python and Pygame are available.",
        "Educational effectiveness: Feedback should clearly indicate correctness and provide the right answer when wrong.",
    ]
    for i, req in enumerate(non_functional, start=1):
        add_paragraph(document, f"NFR{i}: {req}")


def add_section_design(document: Document):
    add_heading(document, "6. System Design", level=1)

    add_heading(document, "6.1 Use Case Description", level=2)
    add_paragraph(document, "Primary Actor: Player")
    add_paragraph(document, "Goal: Learn and recall full meanings of technology abbreviations while earning points.")
    add_paragraph(document, "Precondition: Application is launched successfully.")
    add_paragraph(document, "Postcondition: Session ends with final score and progress summary.")

    add_paragraph(document, "Main Success Scenario:", bold=True)
    scenario = [
        "Player opens application and sees main menu.",
        "Player starts game.",
        "System displays an abbreviation.",
        "Player types full meaning and presses Enter.",
        "System checks answer and shows feedback.",
        "System updates score/lives and proceeds to next question.",
        "Process repeats until 20 questions are completed or lives reach zero.",
        "System displays game-over summary and replay option.",
    ]
    for i, step in enumerate(scenario, start=1):
        add_paragraph(document, f"{i}. {step}")

    add_heading(document, "6.2 Flowchart", level=2)
    flowchart = """
+----------------+
|   Start App    |
+--------+-------+
         |
         v
+----------------+
|   Main Menu    |
| Start Button   |
+--------+-------+
         |
         v
+----------------+
| Initialize     |
| score/lives    |
+--------+-------+
         |
         v
+----------------+
| Show Question  |
| (Abbreviation) |
+--------+-------+
         |
         v
+----------------------+
| Get User Text Input  |
+--------+-------------+
         |
         v
+------------------------+
| Enter Pressed or Timer |
| Expires                |
+-----------+------------+
            |
            v
+------------------------------+
| Check Answer                 |
| Correct? score++ else lives- |
+-----------+------------------+
            |
            v
+--------------------------+
| More Questions and Lives |
| available?               |
+--------+-----------------+
         |Yes                      No
         v                         v
+-------------------+      +------------------+
| Next Question     |      |   Game Over      |
+-------------------+      | Final Score      |
                           +--------+---------+
                                    |
                                    v
                           +------------------+
                           | Replay or Exit   |
                           +------------------+
"""
    add_ascii_block(document, "ASCII Flowchart:", flowchart)

    add_heading(document, "6.3 Game Structure Explanation", level=2)
    add_paragraph(
        document,
        "The game uses a state-driven architecture with four key states: MENU, PLAYING, FEEDBACK, and GAME_OVER. "
        "The event handler processes keyboard and mouse actions depending on active state. The update method applies "
        "timer checks and transition logic. The draw method renders the visual scene for each state. This separation "
        "improves clarity and maintainability."
    )

    architecture = """
TechPuzzleGame
|-- handle_events()
|   |-- menu input
|   |-- gameplay input
|   |-- game-over input
|-- update()
|   |-- timer check
|   |-- feedback transitions
|   |-- level progression
|-- draw()
|   |-- draw_menu()
|   |-- draw_game()
|   |-- draw_feedback_overlay()
|   |-- draw_game_over()
|-- submit_answer()
|   |-- normalize input
|   |-- compare with expected
|   |-- update score/lives
|-- next_question()
|   |-- select unused abbreviation
"""
    add_ascii_block(document, "ASCII Game Structure:", architecture)


def add_section_implementation(document: Document, code_text: str):
    add_heading(document, "7. Implementation", level=1)
    add_paragraph(
        document,
        "The implementation was done in Python using Pygame. The source code includes clear constants, a Button helper "
        "class, and a TechPuzzleGame class that manages game states and rendering. The answer-checking method normalizes "
        "both expected and user text to reduce invalid mismatch due to case, extra spaces, or hyphens. The data model uses "
        "a dictionary with more than 20 abbreviations, making the game educational and extendable."
    )

    add_heading(document, "7.1 Key Implementation Components", level=2)
    components = [
        "Data Layer: Abbreviation dictionary stores term-definition pairs.",
        "UI Layer: Buttons, input box, status bar, and feedback overlay drawn with Pygame surfaces.",
        "Logic Layer: Scoring, lives, timer, answer checking, level progression, and state transitions.",
        "Control Layer: Event loop for keyboard and mouse interactions.",
    ]
    for c in components:
        add_paragraph(document, f"- {c}")

    add_heading(document, "7.2 Full Python Pygame Source Code (TechPuzzle)", level=2)
    p = document.add_paragraph("Source file: techpuzzle.py")
    p.runs[0].bold = True

    for line in code_text.splitlines():
        cp = document.add_paragraph()
        run = cp.add_run(line)
        run.font.name = "Consolas"
        run.font.size = Pt(9)


def add_section_testing(document: Document):
    add_heading(document, "8. Testing", level=1)
    add_paragraph(
        document,
        "Testing was carried out using black-box functional testing. The focus was to verify that each core requirement "
        "works as expected from the user perspective. The following table summarizes representative test cases."
    )

    table = document.add_table(rows=1, cols=5)
    hdr = table.rows[0].cells
    hdr[0].text = "Test ID"
    hdr[1].text = "Scenario"
    hdr[2].text = "Input/Action"
    hdr[3].text = "Expected Result"
    hdr[4].text = "Status"

    test_rows = [
        ("TC-01", "Launch application", "Run python techpuzzle.py", "Main menu appears", "Pass"),
        ("TC-02", "Start game", "Click Start Game", "Gameplay screen opens", "Pass"),
        ("TC-03", "Correct answer", "Type valid meaning + Enter", "Score increases and correct feedback shown", "Pass"),
        ("TC-04", "Wrong answer", "Type invalid meaning + Enter", "Lives decrease and correct answer shown", "Pass"),
        ("TC-05", "Timeout", "Wait until timer reaches zero", "Lives decrease and timeout feedback shown", "Pass"),
        ("TC-06", "Level progression", "Answer enough questions", "Level increases and timer reduces", "Pass"),
        ("TC-07", "Game over by lives", "Lose all lives", "Game over screen displayed", "Pass"),
        ("TC-08", "Replay", "Press R or Play Again", "Game state resets and new session starts", "Pass"),
    ]

    for row in test_rows:
        cells = table.add_row().cells
        for idx, value in enumerate(row):
            cells[idx].text = value

    add_heading(document, "8.1 Screenshot Placeholders", level=2)
    placeholders = [
        "Screenshot 1: Main Menu Screen [Insert image here]",
        "Screenshot 2: Gameplay Screen with Abbreviation and Input Box [Insert image here]",
        "Screenshot 3: Correct Answer Feedback Overlay [Insert image here]",
        "Screenshot 4: Wrong Answer Feedback Overlay [Insert image here]",
        "Screenshot 5: Game Over Screen with Final Score [Insert image here]",
    ]
    for ph in placeholders:
        add_paragraph(document, ph)


def add_section_challenges(document: Document):
    add_heading(document, "9. Challenges Faced", level=1)
    add_paragraph(
        document,
        "One major challenge was answer validation. Learners may type valid meanings with slight spacing differences, mixed "
        "uppercase/lowercase, or hyphenation differences. A strict string comparison would incorrectly mark many acceptable "
        "answers as wrong. This was solved by implementing normalization that trims extra spaces, replaces hyphens with spaces, "
        "and compares lowercase forms."
    )
    add_paragraph(
        document,
        "Another challenge was balancing educational value and game pressure. Very short timers can frustrate new players, "
        "while very long timers reduce challenge. The final design uses three levels with decreasing time limits to maintain "
        "progressive challenge."
    )
    add_paragraph(
        document,
        "A third challenge involved maintaining readable user interface layout across different screen sizes. This was managed "
        "through structured panels, consistent font hierarchy, and clear color contrast for status information and feedback."
    )


def add_section_conclusion(document: Document):
    add_heading(document, "10. Conclusion", level=1)
    add_paragraph(
        document,
        "TechPuzzle successfully demonstrates the design and implementation of a 2D educational game prototype using Python and "
        "Pygame. The project meets stated requirements, including menu navigation, score and lives/timer systems, multiple levels, "
        "user input handling, instant feedback, and game-over workflow."
    )
    add_paragraph(
        document,
        "From an academic perspective, the project connects computer graphics principles with software engineering documentation "
        "and testing discipline. From an educational perspective, it provides an engaging way for students to practice technical "
        "terminology through active recall."
    )


def add_section_recommendations(document: Document):
    add_heading(document, "11. Recommendations", level=1)
    recommendations = [
        "Add categories (hardware, networking, programming, web) to improve topic organization.",
        "Include audio cues and simple animations to improve immersion and learner motivation.",
        "Add a persistent leaderboard using local file storage or lightweight database.",
        "Provide beginner/normal/advanced difficulty options.",
        "Add multilingual support for broader educational use.",
        "Integrate analytics to track common wrong answers and guide revision topics.",
    ]
    for i, item in enumerate(recommendations, start=1):
        add_paragraph(document, f"{i}. {item}")


def add_section_career(document: Document):
    add_heading(document, "12. Career Roadmap in Graphics", level=1)

    add_heading(document, "12.1 Skills Needed to Become a Game Developer", level=2)
    game_dev_skills = [
        "Programming fundamentals (Python, C#, C++ or JavaScript depending on engine).",
        "Data structures and algorithms for gameplay systems.",
        "2D/3D mathematics (vectors, coordinates, interpolation, transforms).",
        "Game engine workflow (Unity, Unreal Engine, or Godot).",
        "Gameplay architecture (state machines, event systems, scene management).",
        "UI/UX understanding for interactive experiences.",
        "Version control (Git) and collaborative workflow.",
        "Debugging, optimization, and testing for stable releases.",
    ]
    for s in game_dev_skills:
        add_paragraph(document, f"- {s}")

    add_heading(document, "12.2 Skills Needed to Become a 3D Modeler", level=2)
    modeler_skills = [
        "Solid foundation in drawing, form, anatomy, and perspective.",
        "3D modeling topology and edge-flow principles.",
        "UV unwrapping and texture mapping.",
        "Digital sculpting and retopology.",
        "Material creation and physically based rendering (PBR).",
        "Lighting and rendering pipeline understanding.",
        "Portfolio development and presentation skills.",
        "Communication skills for working with art directors and developers.",
    ]
    for s in modeler_skills:
        add_paragraph(document, f"- {s}")

    add_heading(document, "12.3 Recommended Software", level=2)
    software = [
        "Game Engines: Unity, Unreal Engine, Godot.",
        "Programming and Prototyping: Python, VS Code, PyCharm.",
        "3D Modeling: Blender, Autodesk Maya, 3ds Max.",
        "Texturing: Adobe Substance 3D Painter, Quixel Mixer.",
        "2D Art and UI: Adobe Photoshop, Krita, Figma.",
        "Version Control: Git, GitHub, GitLab.",
    ]
    for s in software:
        add_paragraph(document, f"- {s}")

    add_heading(document, "12.4 Learning Roadmap (Step-by-Step)", level=2)
    roadmap = [
        "Stage 1 (0-3 months): Learn programming basics and simple graphics concepts.",
        "Stage 2 (3-6 months): Build small 2D games and practice user input/event logic.",
        "Stage 3 (6-12 months): Learn an industry game engine and complete portfolio projects.",
        "Stage 4 (12-18 months): Collaborate on team projects, join game jams, and improve polish.",
        "Stage 5 (18+ months): Specialize in gameplay programming, technical art, or 3D pipeline.",
    ]
    for s in roadmap:
        add_paragraph(document, f"- {s}")

    add_heading(document, "12.5 Certifications", level=2)
    certs = [
        "Unity Certified Associate / Professional pathways.",
        "Autodesk Certified Professional (Maya/3ds Max tracks).",
        "Adobe Certified Professional for digital media tools.",
        "Coursera/edX certificates in game design and computer graphics.",
        "Google UX Design or equivalent UI/UX certification for interface-focused roles.",
    ]
    for c in certs:
        add_paragraph(document, f"- {c}")

    add_heading(document, "12.6 Career Opportunities", level=2)
    opportunities = [
        "Junior Game Developer",
        "Gameplay Programmer",
        "Technical Artist",
        "3D Modeler",
        "Environment Artist",
        "UI Artist / UI Developer",
        "Simulation Developer",
        "Educational Game Designer",
        "AR/VR Content Developer",
        "Freelance Digital Artist and Asset Creator",
    ]
    for c in opportunities:
        add_paragraph(document, f"- {c}")


def add_section_reflection(document: Document):
    add_heading(document, "13. Personal Reflection", level=1)
    add_paragraph(
        document,
        "Developing TechPuzzle improved both technical and academic skills. On the technical side, I practiced event-driven "
        "programming, state management, collision-free UI layout, text input handling, and validation logic in Pygame. On the "
        "academic side, I learned how to transform source code into a complete software engineering report with requirements, "
        "design models, and evidence-based testing."
    )
    add_paragraph(
        document,
        "The assignment also strengthened my understanding of the relationship between graphics design and software behavior. "
        "A game is not only about code correctness; visual hierarchy, typography, color contrast, spacing, and timing directly "
        "influence user experience. Finally, preparing the career roadmap section helped connect classroom learning to practical "
        "industry pathways and long-term professional growth."
    )


def add_section_references(document: Document):
    add_heading(document, "14. References (APA Style)", level=1)
    refs = [
        "Gee, J. P. (2003). What video games have to teach us about learning and literacy. Palgrave Macmillan.",
        "McGonigal, J. (2011). Reality is broken: Why games make us better and how they can change the world. Penguin Press.",
        "Salen, K., & Zimmerman, E. (2004). Rules of play: Game design fundamentals. MIT Press.",
        "Python Software Foundation. (2026). Python documentation. https://docs.python.org/3/",
        "Pygame Community. (2026). Pygame documentation. https://www.pygame.org/docs/",
        "Unity Technologies. (2026). Unity learn and certification pathways. https://unity.com/",
        "Epic Games. (2026). Unreal engine documentation. https://dev.epicgames.com/documentation",
        "Blender Foundation. (2026). Blender manual. https://docs.blender.org/manual/",
    ]
    for r in refs:
        add_paragraph(document, r)


def add_appendices(document: Document, code_text: str):
    add_heading(document, "15. Appendices", level=1)

    add_heading(document, "Appendix A: Full Source Code", level=2)
    for line in code_text.splitlines():
        p = document.add_paragraph()
        run = p.add_run(line)
        run.font.name = "Consolas"
        run.font.size = Pt(8.5)

    add_heading(document, "Appendix B: Sample Screenshot Placeholders", level=2)
    samples = [
        "Figure B1: Main Menu - [Insert Screenshot]",
        "Figure B2: Active Gameplay - [Insert Screenshot]",
        "Figure B3: Correct Feedback Popup - [Insert Screenshot]",
        "Figure B4: Wrong Feedback Popup - [Insert Screenshot]",
        "Figure B5: Final Result Screen - [Insert Screenshot]",
    ]
    for s in samples:
        add_paragraph(document, s)

    add_heading(document, "Appendix C: Future Improvements", level=2)
    improvements = [
        "Online multiplayer quiz mode.",
        "Cloud-based leaderboard and profile login.",
        "Voice input support for accessibility.",
        "Adaptive difficulty based on player performance.",
        "Teacher analytics dashboard for classroom use.",
        "Curriculum-aligned content packs for different modules.",
    ]
    for s in improvements:
        add_paragraph(document, f"- {s}")


def add_extra_materials(document: Document):
    add_heading(document, "16. Presentation Outline", level=1)
    outline_text = (BASE_DIR / "presentation_outline.md").read_text(encoding="utf-8")
    for line in outline_text.splitlines():
        if line.strip() == "":
            continue
        add_paragraph(document, line.replace("#", "").strip())

    add_heading(document, "17. Viva / Oral Defense Questions and Answers", level=1)
    viva_text = (BASE_DIR / "viva_questions_answers.md").read_text(encoding="utf-8")
    for line in viva_text.splitlines():
        if line.strip() == "":
            continue
        add_paragraph(document, line.replace("#", "").strip())

    add_heading(document, "18. Installation Steps for Running the Game", level=1)
    install_text = (BASE_DIR / "installation_steps.md").read_text(encoding="utf-8")
    for line in install_text.splitlines():
        if line.strip() == "":
            continue
        add_paragraph(document, line.replace("#", "").strip())


def main():
    code_text = GAME_CODE_PATH.read_text(encoding="utf-8")

    doc = Document()
    set_default_style(doc)

    add_cover_page(doc)

    add_heading(doc, "Table of Contents", level=1)
    toc_para = doc.add_paragraph()
    add_toc_field(toc_para)
    doc.add_page_break()

    add_section_intro(doc)
    add_section_objectives(doc)
    add_section_overview(doc)
    add_section_literature(doc)
    add_section_analysis(doc)
    add_section_design(doc)
    add_section_implementation(doc, code_text)
    add_section_testing(doc)
    add_section_challenges(doc)
    add_section_conclusion(doc)
    add_section_recommendations(doc)
    add_section_career(doc)
    add_section_reflection(doc)
    add_section_references(doc)
    add_appendices(doc, code_text)
    add_extra_materials(doc)

    doc.save(OUTPUT_DOCX)
    print(f"Generated: {OUTPUT_DOCX}")


if __name__ == "__main__":
    main()
