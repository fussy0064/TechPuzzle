# Viva / Oral Defense Questions and Suggested Answers

1. What is TechPuzzle?
Answer: TechPuzzle is a 2D educational puzzle game built with Python and Pygame. It helps learners understand technology abbreviations by asking them to type full meanings.

2. Why did you choose Python and Pygame?
Answer: Python is beginner-friendly and fast to develop with. Pygame provides simple tools for graphics, events, and keyboard input, making it suitable for educational game prototypes.

3. What is the core gameplay loop?
Answer: The game shows an abbreviation, receives typed input, validates the answer, gives feedback, updates score/lives, and moves to the next question until completion or game over.

4. How does the game support learning?
Answer: It uses active recall. Players must remember and type full terms, which improves memory better than passive reading.

5. How many abbreviations are included?
Answer: The prototype includes more than 20 abbreviations, including CPU, GPU, RAM, BIOS, HTML, CSS, AI, LAN, WAN, USB, and others.

6. How did you handle user input variations?
Answer: The game normalizes text by ignoring case differences, extra spaces, and hyphens. This reduces unfair marking.

7. What are the major game states?
Answer: Menu state, Playing state, Feedback state, and Game Over state.

8. How are levels implemented?
Answer: There are three levels. As the player progresses, time limits become shorter to increase difficulty.

9. What are your functional requirements?
Answer: Start game from menu, receive keyboard input, evaluate answers, show feedback, track score, track lives/timer, manage levels, and display game-over results.

10. What are your non-functional requirements?
Answer: Fast response, easy UI, readable text, stable behavior, and compatibility with standard desktop systems.

11. What testing approach did you use?
Answer: I used functional black-box test cases to verify each requirement, including correct/wrong input, timeout behavior, and replay behavior.

12. What challenges did you face?
Answer: Difficulty balancing challenge level, string validation differences, and ensuring smooth transitions between states.

13. What did you learn from this project?
Answer: I learned practical game-state management, event-driven programming in Pygame, and formal software documentation for academic submission.

14. How can this prototype be improved?
Answer: Add audio, animations, difficulty modes, persistent leaderboard, random categories, and a database-backed user profile system.

15. How does this project relate to computer graphics design?
Answer: It uses 2D visual layout, interface design, typography, color choices, and scene/state presentation, which are key parts of graphics-driven application development.
