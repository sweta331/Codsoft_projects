import pygame
import sys
from board import check_winner
from ai import get_best_move
 
# ── Settings ──────────────────────────────────────────────
WIDTH, HEIGHT = 540, 620
BOARD_SIZE     = 540
CELL           = BOARD_SIZE // 3
 
BG_COLOR       = (15,  15,  25)
LINE_COLOR     = (60,  60,  90)
X_COLOR        = (100, 180, 255)
O_COLOR        = (255, 100, 110)
WIN_COLOR      = (80,  220, 160)
TEXT_COLOR     = (220, 220, 230)
BAR_COLOR      = (25,  25,  40)
 
LINE_WIDTH     = 4
SYMBOL_WIDTH   = 8
SYMBOL_PADDING = 55
 
# ── Setup ──────────────────────────────────────────────────
pygame.init()
screen  = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic-Tac-Toe  —  AI vs Human")
 
font_big   = pygame.font.SysFont("segoeui", 30, bold=True)
font_small = pygame.font.SysFont("segoeui", 20)
 
board    = [" "] * 9
game_over = False
status    = "Your turn  —  you are X"
win_line  = []
 
# ── Draw grid ──────────────────────────────────────────────
def draw_grid():
    screen.fill(BG_COLOR)
    pygame.draw.rect(screen, BAR_COLOR, (0, BOARD_SIZE, WIDTH, HEIGHT - BOARD_SIZE))
 
    for i in range(1, 3):
        pygame.draw.line(screen, LINE_COLOR, (i * CELL, 0),       (i * CELL, BOARD_SIZE), LINE_WIDTH)
        pygame.draw.line(screen, LINE_COLOR, (0, i * CELL),       (BOARD_SIZE, i * CELL), LINE_WIDTH)
 
# ── Draw X and O symbols ───────────────────────────────────
def draw_symbols():
    for idx, val in enumerate(board):
        row = idx // 3
        col = idx  % 3
        cx  = col * CELL + CELL // 2
        cy  = row * CELL + CELL // 2
 
        if val == "X":
            p  = SYMBOL_PADDING
            c  = WIN_COLOR if idx in win_line else X_COLOR
            pygame.draw.line(screen, c,
                (col*CELL+p, row*CELL+p),
                (col*CELL+CELL-p, row*CELL+CELL-p), SYMBOL_WIDTH)
            pygame.draw.line(screen, c,
                (col*CELL+CELL-p, row*CELL+p),
                (col*CELL+p, row*CELL+CELL-p), SYMBOL_WIDTH)
 
        elif val == "O":
            c = WIN_COLOR if idx in win_line else O_COLOR
            pygame.draw.circle(screen, c, (cx, cy),
                               CELL // 2 - SYMBOL_PADDING + 10, SYMBOL_WIDTH)
 
# ── Draw status bar ────────────────────────────────────────
def draw_status():
    bar_y  = BOARD_SIZE + 10
    label  = font_big.render(status, True, TEXT_COLOR)
    rect   = label.get_rect(center=(WIDTH // 2, bar_y + 25))
    screen.blit(label, rect)
 
    hint = font_small.render("R = restart    ESC = quit", True, (100, 100, 130))
    screen.blit(hint, hint.get_rect(center=(WIDTH // 2, bar_y + 60)))
 
# ── Find winning cells ─────────────────────────────────────
WINS = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
 
def get_win_line(b):
    for a, c, e in WINS:
        if b[a] == b[c] == b[e] != " ":
            return [a, c, e]
    return []
 
# ── Reset game ─────────────────────────────────────────────
def reset():
    global board, game_over, status, win_line
    board     = [" "] * 9
    game_over = False
    status    = "Your turn  —  you are X"
    win_line  = []
 
# ── AI move ────────────────────────────────────────────────
def ai_move():
    global game_over, status, win_line
    move = get_best_move(board)
    if move != -1:
        board[move] = "O"
        result = check_winner(board)
        if result:
            win_line  = get_win_line(board)
            game_over = True
            status    = "AI wins!  Press R to restart" if result != "Draw" else "It's a draw!  Press R to restart"
 
# ── Main loop ──────────────────────────────────────────────
clock = pygame.time.Clock()
 
while True:
    for event in pygame.event.get():
 
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()
 
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:   reset()
            if event.key == pygame.K_ESCAPE: pygame.quit(); sys.exit()
 
        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            mx, my = pygame.mouse.get_pos()
            if my < BOARD_SIZE:
                col = mx // CELL
                row = my // CELL
                idx = row * 3 + col
 
                if board[idx] == " ":
                    board[idx] = "X"
                    result = check_winner(board)
 
                    if result:
                        win_line  = get_win_line(board)
                        game_over = True
                        status    = "You win!  Press R to restart" if result != "Draw" else "It's a draw!  Press R to restart"
                    else:
                        status = "AI is thinking..."
                        draw_grid(); draw_symbols(); draw_status()
                        pygame.display.update()
                        pygame.time.delay(400)
                        ai_move()
                        if not game_over:
                            status = "Your turn  —  you are X"
 
    draw_grid()
    draw_symbols()
    draw_status()
    pygame.display.flip()
    clock.tick(60)