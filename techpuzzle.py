import random
import sys
import pygame

# -----------------------------
# Configuration
# -----------------------------
WIDTH, HEIGHT = 1000, 640
FPS = 60
FONT_NAME = "arial"

WHITE = (245, 245, 245)
BLACK = (20, 20, 20)
BLUE = (46, 104, 255)
GREEN = (34, 139, 34)
RED = (200, 40, 40)
GRAY = (120, 120, 120)
BG = (18, 28, 44)
CARD = (36, 54, 78)
YELLOW = (255, 210, 90)

# At least 20 abbreviations with full meanings
ABBREVIATIONS = {
    "CPU": "Central Processing Unit",
    "GPU": "Graphics Processing Unit",
    "RAM": "Random Access Memory",
    "ROM": "Read Only Memory",
    "SSD": "Solid State Drive",
    "HDD": "Hard Disk Drive",
    "HTML": "HyperText Markup Language",
    "CSS": "Cascading Style Sheets",
    "AI": "Artificial Intelligence",
    "BIOS": "Basic Input Output System",
    "LAN": "Local Area Network",
    "WAN": "Wide Area Network",
    "USB": "Universal Serial Bus",
    "OS": "Operating System",
    "API": "Application Programming Interface",
    "URL": "Uniform Resource Locator",
    "HTTP": "HyperText Transfer Protocol",
    "HTTPS": "HyperText Transfer Protocol Secure",
    "DNS": "Domain Name System",
    "SQL": "Structured Query Language",
    "GUI": "Graphical User Interface",
    "CLI": "Command Line Interface",
    "JSON": "JavaScript Object Notation",
    "XML": "eXtensible Markup Language",
}


class Button:
    def __init__(self, rect, text, color=BLUE, hover_color=(25, 75, 205)):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.color = color
        self.hover_color = hover_color

    def draw(self, surface, font, mouse_pos):
        color = self.hover_color if self.rect.collidepoint(mouse_pos) else self.color
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        label = font.render(self.text, True, WHITE)
        label_rect = label.get_rect(center=self.rect.center)
        surface.blit(label, label_rect)

    def is_clicked(self, event):
        return event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos)


class TechPuzzleGame:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("TechPuzzle - 2D Educational Game")
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()

        self.title_font = pygame.font.SysFont(FONT_NAME, 56, bold=True)
        self.h1_font = pygame.font.SysFont(FONT_NAME, 38, bold=True)
        self.h2_font = pygame.font.SysFont(FONT_NAME, 30, bold=True)
        self.body_font = pygame.font.SysFont(FONT_NAME, 24)
        self.small_font = pygame.font.SysFont(FONT_NAME, 20)

        self.start_btn = Button((WIDTH // 2 - 120, HEIGHT // 2 + 50, 240, 60), "Start Game")
        self.restart_btn = Button((WIDTH // 2 - 140, HEIGHT // 2 + 90, 280, 60), "Play Again")

        self.running = True
        self.state = "MENU"
        self.reset_game()

    @staticmethod
    def normalize_text(text):
        # Normalize answer text for fair comparison
        return " ".join(text.lower().strip().replace("-", " ").split())

    def reset_game(self):
        self.level = 1
        self.score = 0
        self.lives = 3
        self.questions_answered = 0
        self.level_question_target = {1: 5, 2: 7, 3: 8}  # Total = 20
        self.time_limit_by_level = {1: 60, 2: 15, 3: 12}
        self.current_input = ""
        self.feedback = ""
        self.feedback_color = WHITE
        self.feedback_end_time = 0
        self.completed = False

        self.used_keys = set()
        self.current_key = ""
        self.current_answer = ""
        self.question_start_ticks = pygame.time.get_ticks()
        self.next_question()

    def next_question(self):
        available = [k for k in ABBREVIATIONS.keys() if k not in self.used_keys]

        if not available:
            self.completed = True
            self.state = "GAME_OVER"
            return

        self.current_key = random.choice(available)
        self.current_answer = ABBREVIATIONS[self.current_key]
        self.current_input = ""
        self.question_start_ticks = pygame.time.get_ticks()

    def level_up_if_needed(self):
        # Move to next level when target count is reached
        threshold_1 = self.level_question_target[1]
        threshold_2 = threshold_1 + self.level_question_target[2]

        if self.questions_answered >= threshold_2 and self.level < 3:
            self.level = 3
            self.feedback = "Welcome to Level 3! Final challenge."
            self.feedback_color = YELLOW
            self.feedback_end_time = pygame.time.get_ticks() + 1500
        elif self.questions_answered >= threshold_1 and self.level < 2:
            self.level = 2
            self.feedback = "Great! Level 2 started."
            self.feedback_color = YELLOW
            self.feedback_end_time = pygame.time.get_ticks() + 1500

    def get_time_left(self):
        elapsed = (pygame.time.get_ticks() - self.question_start_ticks) / 1000
        return max(0, self.time_limit_by_level[self.level] - elapsed)

    def submit_answer(self):
        user = self.normalize_text(self.current_input)
        expected = self.normalize_text(self.current_answer)

        self.used_keys.add(self.current_key)
        self.questions_answered += 1

        if user == expected:
            self.score += 10 + (self.level * 2)
            self.feedback = f"Correct! {self.current_key} = {self.current_answer}"
            self.feedback_color = GREEN
        else:
            self.lives -= 1
            self.feedback = f"Wrong! Correct answer: {self.current_answer}"
            self.feedback_color = RED

        self.feedback_end_time = pygame.time.get_ticks() + 1500
        self.state = "FEEDBACK"

        if self.questions_answered >= 20 or self.lives <= 0:
            self.completed = self.lives > 0 and self.questions_answered >= 20
            self.state = "GAME_OVER"
            return

        self.level_up_if_needed()

    def update(self):
        if self.state == "PLAYING":
            if self.get_time_left() <= 0:
                self.used_keys.add(self.current_key)
                self.questions_answered += 1
                self.lives -= 1
                self.feedback = f"Time up! Correct answer: {self.current_answer}"
                self.feedback_color = RED
                self.feedback_end_time = pygame.time.get_ticks() + 1500
                self.state = "FEEDBACK"

                if self.questions_answered >= 20 or self.lives <= 0:
                    self.completed = self.lives > 0 and self.questions_answered >= 20
                    self.state = "GAME_OVER"
                    return

                self.level_up_if_needed()

        elif self.state == "FEEDBACK":
            if pygame.time.get_ticks() >= self.feedback_end_time:
                self.state = "PLAYING"
                self.next_question()

    def draw_header(self):
        # Top status bar with level, score, lives, progress and timer
        pygame.draw.rect(self.screen, CARD, (20, 20, WIDTH - 40, 78), border_radius=12)
        timer_txt = f"Time: {self.get_time_left():.1f}s" if self.state in {"PLAYING", "FEEDBACK"} else "Time: -"

        left = self.small_font.render(f"Level: {self.level}", True, WHITE)
        mid = self.small_font.render(f"Score: {self.score}", True, WHITE)
        lives = self.small_font.render(f"Lives: {self.lives}", True, WHITE)
        prog = self.small_font.render(f"Progress: {self.questions_answered}/20", True, WHITE)
        timer = self.small_font.render(timer_txt, True, YELLOW)

        self.screen.blit(left, (40, 48))
        self.screen.blit(mid, (180, 48))
        self.screen.blit(lives, (320, 48))
        self.screen.blit(prog, (470, 48))
        self.screen.blit(timer, (760, 48))

    def draw_menu(self):
        self.screen.fill(BG)
        title = self.title_font.render("TechPuzzle", True, WHITE)
        subtitle = self.body_font.render("Type the full meaning of each technology abbreviation", True, WHITE)
        hint = self.small_font.render("Press ENTER to start or click the button", True, GRAY)

        self.screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 90)))
        self.screen.blit(subtitle, subtitle.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 25)))
        self.screen.blit(hint, hint.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 140)))

        self.start_btn.draw(self.screen, self.body_font, pygame.mouse.get_pos())

    def draw_game(self):
        self.screen.fill(BG)
        self.draw_header()

        pygame.draw.rect(self.screen, CARD, (120, 140, WIDTH - 240, 380), border_radius=16)

        q_label = self.h2_font.render("Abbreviation:", True, WHITE)
        q_value = self.h1_font.render(self.current_key, True, YELLOW)
        prompt = self.body_font.render("Type the full meaning and press ENTER:", True, WHITE)

        self.screen.blit(q_label, (200, 190))
        self.screen.blit(q_value, (440, 186))
        self.screen.blit(prompt, (200, 260))

        input_box = pygame.Rect(200, 300, 600, 52)
        pygame.draw.rect(self.screen, WHITE, input_box, border_radius=8)
        pygame.draw.rect(self.screen, BLUE, input_box, 3, border_radius=8)

        user_surface = self.body_font.render(self.current_input, True, BLACK)
        self.screen.blit(user_surface, (input_box.x + 12, input_box.y + 12))

        helper = self.small_font.render("Tip: Use spaces naturally. Comparison is case-insensitive.", True, GRAY)
        self.screen.blit(helper, (200, 370))

    def draw_feedback_overlay(self):
        if self.state != "FEEDBACK":
            return

        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 100))
        self.screen.blit(overlay, (0, 0))

        box = pygame.Rect(120, 240, WIDTH - 240, 120)
        pygame.draw.rect(self.screen, CARD, box, border_radius=12)
        pygame.draw.rect(self.screen, self.feedback_color, box, 3, border_radius=12)

        msg = self.body_font.render(self.feedback, True, WHITE)
        self.screen.blit(msg, msg.get_rect(center=box.center))

    def draw_game_over(self):
        self.screen.fill(BG)
        title_text = "Congratulations! You Completed TechPuzzle" if self.completed else "Game Over"
        title_color = GREEN if self.completed else RED

        title = self.h1_font.render(title_text, True, title_color)
        score = self.body_font.render(f"Final Score: {self.score}", True, WHITE)
        answered = self.body_font.render(f"Questions Answered: {self.questions_answered}/20", True, WHITE)
        lives = self.body_font.render(f"Lives Remaining: {self.lives}", True, WHITE)
        note = self.small_font.render("Press R to replay or ESC to quit", True, GRAY)

        self.screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 110)))
        self.screen.blit(score, score.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 20)))
        self.screen.blit(answered, answered.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20)))
        self.screen.blit(lives, lives.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 60)))
        self.screen.blit(note, note.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 170)))

        self.restart_btn.draw(self.screen, self.body_font, pygame.mouse.get_pos())

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if self.state == "MENU":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    self.state = "PLAYING"
                if self.start_btn.is_clicked(event):
                    self.state = "PLAYING"

            elif self.state == "PLAYING":
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        if self.current_input.strip():
                            self.submit_answer()
                    elif event.key == pygame.K_BACKSPACE:
                        self.current_input = self.current_input[:-1]
                    elif event.key == pygame.K_ESCAPE:
                        self.state = "MENU"
                    else:
                        # Accept printable characters only
                        if event.unicode.isprintable() and len(self.current_input) < 70:
                            self.current_input += event.unicode

            elif self.state == "GAME_OVER":
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        self.reset_game()
                        self.state = "PLAYING"
                    elif event.key == pygame.K_ESCAPE:
                        self.running = False

                if self.restart_btn.is_clicked(event):
                    self.reset_game()
                    self.state = "PLAYING"

    def draw(self):
        if self.state == "MENU":
            self.draw_menu()
        elif self.state in {"PLAYING", "FEEDBACK"}:
            self.draw_game()
            self.draw_feedback_overlay()
        elif self.state == "GAME_OVER":
            self.draw_game_over()

        pygame.display.flip()

    def run(self):
        while self.running:
            self.clock.tick(FPS)
            self.handle_events()
            self.update()
            self.draw()

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = TechPuzzleGame()
    game.run()
