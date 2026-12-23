# AI 井字遊戲（使用 Minimax 演算法）
# 本程式使用 ChatGPT 協助撰寫。

board = [' '] * 9
lines = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
         (0, 3, 6), (1, 4, 7), (2, 5, 8),
         (0, 4, 8), (2, 4, 6)]


def show():
    cells = [str(i + 1) if x == ' ' else x
             for i, x in enumerate(board)]
    for i in range(0, 9, 3):
        print(' ' + ' | '.join(cells[i:i+3]))
        if i < 6:
            print('---+---+---')


def winner():
    for a, b, c in lines:
        if board[a] == board[b] == board[c] != ' ':
            return board[a]
    if ' ' not in board:
        return 'draw'
    return None


def minimax(is_ai):
    result = winner()
    if result == 'O':
        return 1
    if result == 'X':
        return -1
    if result == 'draw':
        return 0

    scores = []
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O' if is_ai else 'X'
            scores.append(minimax(not is_ai))
            board[i] = ' '
    return max(scores) if is_ai else min(scores)


def ai_move():
    best_score = -2
    best_move = None
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = minimax(False)
            board[i] = ' '
            if score > best_score:
                best_score = score
                best_move = i
    return best_move


def main():
    board[:] = [' '] * 9
    print('AI 井字遊戲：玩家 X，電腦 O')
    print('請輸入 1～9 選擇位置。')
    while winner() is None:
        show()
        try:
            pos = int(input('你的位置：')) - 1
        except ValueError:
            print('請輸入數字。')
            continue
        if not 0 <= pos < 9 or board[pos] != ' ':
            print('位置無效，請重新輸入。')
            continue
        board[pos] = 'X'
        if winner() is None:
            move = ai_move()
            board[move] = 'O'
            print('電腦選擇：', move + 1)
    show()
    messages = {'X': '你贏了！', 'O': '電腦獲勝！', 'draw': '平手！'}
    print(messages[winner()])


if __name__ == '__main__':
    main()
