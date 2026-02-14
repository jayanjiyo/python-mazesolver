import gui_core as gui
import random

#탈출게임에 오신 것을 환영합니다~*~*
#15초 안에 출구를 찾아 탈출하세요.
#키보드 상하좌우키를 사용하세요.
#출구는 아래 미로 맨 밑줄 다섯 개 중 하나입니다.
#1cho만에 클리어할 수 있는 방법이 존재할지도?
#현재까지 정식 최고기록은 6.134초 입니다.
#현재까지 최고기록은 0.290초 입니다.

w = gui.Window('Maze Solver')


def initialize(timestamp):
    # Maze map
    w.data.maze = [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1],
        [1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1],
        [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1],
        [1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1],
        [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
        [1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ]

    # Maze dimensions
    w.data.maze_width = len(w.data.maze[0])
    w.data.maze_height = len(w.data.maze)

    # Cell size
    w.data.cell_size = 35

    # Character position
    w.data.character_x = 1
    w.data.character_y = 1


    # Draw maze
    for y in range(w.data.maze_height):
        for x in range(w.data.maze_width):
            if w.data.maze[y][x] == 1:
                w.newRectangle(x * w.data.cell_size, y * w.data.cell_size, w.data.cell_size, w.data.cell_size, 'red')

    # Draw character
    w.data.character = w.newOval(w.data.character_x * w.data.cell_size + w.data.cell_size // 4,
                                 w.data.character_y * w.data.cell_size + w.data.cell_size // 4,
                                 w.data.cell_size // 2, w.data.cell_size // 2, 'black')


    # Time given
    w.data.start_time = timestamp

    # Create a text object to display the timer
    w.data.timer_text = w.newText(w.data.maze_width * w.data.cell_size - 100, 20, 100, '', 'black', 'e')

    # Time spent to clear
    w.data.clear_time = 0

    w.data.isGameOver = False

    # Store the object numbers of the maze cells
    w.data.maze_cells = []

def update(timestamp):
    # cheating method/ move directly to the end when c is pressed
    if w.keys['c'] and not w.data.isGameOver:
        # Move the character directly to (14, 8)
        w.data.character_x = 9
        w.data.character_y = 13
        # Reset the space bar key state
        w.keys[' '] = False
        return


    # Closing tab when lost
    if w.data.isGameOver:
        if w.keys['Return']:
            w.stop()
        return

    # Check if time is up
    if timestamp - w.data.start_time > 15:
        w.data.isGameOver = True
        w.setTitle('시간 초과입니다. tab return to exit')
        w.recolorObject(w.data.character, 'red')

    # Calculate the remaining time
    remaining_time = max(0, 15 - (timestamp - w.data.start_time))

    # Update the timer text
    w.setText(w.data.timer_text, f'Time: {remaining_time:.1f}')

    # Move character based on arrow key input
    if w.keys['Left'] and w.data.maze[w.data.character_y][w.data.character_x - 1] == 0:
        w.data.character_x -= 1
    elif w.keys['Right'] and w.data.maze[w.data.character_y][w.data.character_x + 1] == 0:
        w.data.character_x += 1
    elif w.keys['Up'] and w.data.maze[w.data.character_y - 1][w.data.character_x] == 0:
        w.data.character_y -= 1
    elif w.keys['Down'] and w.data.maze[w.data.character_y + 1][w.data.character_x] == 0:
        w.data.character_y += 1
  

    # Update the character's position
    w.moveObject(w.data.character,
                 w.data.character_x * w.data.cell_size + w.data.cell_size // 4,
                 w.data.character_y * w.data.cell_size + w.data.cell_size // 4)

    # Check if the character reached the exit (14, 9) within the time limit
    if w.data.character_x == 9 and w.data.character_y == 14 and timestamp - w.data.start_time <= 15:
        w.data.isGameOver = True
        w.data.clear_time = timestamp - w.data.start_time
        w.setTitle('You Win!' + str(w.data.clear_time) + '초 만에 클리어!' + 'tab return to exit')
        
w.initialize = initialize
w.update = update

w.start()
