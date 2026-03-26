# Gomoku Game with AI Opponent

class Gomoku:
    def __init__(self, size=15):
        self.size = size
        self.board = [[' ' for _ in range(size)] for _ in range(size)]
        self.current_player = 'X'

    def display_board(self):
        print('\n'.join(['|'.join(row) for row in self.board]))

    def place_move(self, row, col):
        if self.board[row][col] == ' ':
            self.board[row][col] = self.current_player
            return True
        return False

    def switch_player(self):
        self.current_player = 'O' if self.current_player == 'X' else 'X'

    def check_winner(self):
        # Check rows, columns and diagonals for a win condition.
        for row in range(self.size):
            for col in range(self.size):
                if self.board[row][col] == ' ':
                    continue
                if (self.check_direction(row, col, 1, 0) or  # Horizontal move
                    self.check_direction(row, col, 0, 1) or  # Vertical
                    self.check_direction(row, col, 1, 1) or  # Diagonal down-right
                    self.check_direction(row, col, 1, -1)):  # Diagonal down-left
                    return self.board[row][col]
        return None

    def check_direction(self, row, col, delta_row, delta_col):
        count = 0
        player = self.board[row][col]
        for _ in range(5):
            if (0 <= row < self.size and 0 <= col < self.size and
                    self.board[row][col] == player):
                count += 1
            else:
                break
            row += delta_row
            col += delta_col
        return count == 5

    def ai_move(self):
        # Simple AI that places a move on the first available space.
        for row in range(self.size):
            for col in range(self.size):
                if self.board[row][col] == ' ':
                    self.place_move(row, col)
                    return

    def play_game(self):
        while True:
            self.display_board()
            if self.current_player == 'X':
                row, col = map(int, input('Enter your move (row col): ').split())
                valid_move = self.place_move(row, col)
                if not valid_move:
                    print('Invalid move, try again.')
                    continue
            else:
                self.ai_move()
            if winner := self.check_winner():
                self.display_board()
                print(f'Player {winner} wins!')
                break
            self.switch_player()

if __name__ == '__main__':
    game = Gomoku()
    game.play_game()