import gui_core as gui
import random

w = gui.Window('시작하려면 엔터 키를 누르세요')

def initialize(timestamp):
    # 나중에 3번 그림을 다루고 싶을 때 w.data.numbers[3]과 같이 적으면 되도록 만들어 두었어요.
    # 0번째 자리에는 '배경 네모'의 일련 번호를 담아 두었어요.
    # (준비해 둔 숫자 그림의 가로/세로 길이는 각각 40이에요)
    w.data.numbers = [
        w.newRectangle(0, 0, 800, 600, 'white'),
        w.newImage(120, 20, '1.png', isVisible=False),
        w.newImage(250, 20, '2.png', isVisible=False),
        w.newImage(380, 20, '3.png', isVisible=False),
        w.newImage(510, 20, '4.png', isVisible=False),
        w.newImage(640, 20, '5.png', isVisible=False),
        ]
    
    # 이번 state에 진입한 시각
    w.data.time_start = 0

    # 다음 state로 넘어갈 예정 시각
    w.data.time_end = 0

    # 대기 상태를 지속할 최소 시간
    w.data.min_duration_wait = 0.5

    # 대기 상태를 지속할 최대 시간
    w.data.max_duration_wait = 3.0

    # 출제 상태를 지속할 시간
    w.data.duration_game = 1.0

    # 결과 확인 상태를 지속할 시간
    w.data.duration_result = 3.0

    # 이번 프레임의 state 값
    w.data.state = 0

    # 직전 프레임의 state 값
    w.data.previous_state = 0

    


def update(timestamp):
    if w.data.state == 0:
        # 엔터 키를 치면 대기 상태로 전환
        if w.keys['Return']:
            w.setTitle('기다리는 중...')
            
            w.showObject(w.data.numbers[1])
            w.showObject(w.data.numbers[2])
            w.showObject(w.data.numbers[3])
            w.showObject(w.data.numbers[4])
            w.showObject(w.data.numbers[5])
            
            w.data.time_start = timestamp
            w.data.time_end = timestamp + random.random() * (w.data.max_duration_wait - w.data.min_duration_wait) + w.data.min_duration_wait
            
            w.data.state = 1
    elif w.data.state == 1:
        # 매 프레임마다 숫자들의 위치를 변경함
        for idx_toMove in range(1, 6):
            # 이 때 숫자 그림들이 서로 겹치지 않도록,
            # 겹침이 확인되면 위치를 다시 변경하도록 만듦
            isStacked = True
            
            while isStacked:
                isStacked = False
                
                # 새 위치 뽑기
                new_x1 = random.randint(0, 760)
                new_y1 = random.randint(0, 560)
                new_x2 = new_x1 + 40
                new_y2 = new_y1 + 40

                for idx_toCheck in range(1, idx_toMove):
                    # (x1, y1, x2, y2) 순으로 담아 return해 줌.
                    # 아래에서는 보기 쉽게 각각의 이름에 따로 담아 사용함
                    old_x1, old_y1 = w.getPosition(w.data.numbers[idx_toCheck])
                    old_x2 = old_x1 + 40
                    old_y2 = old_y1 + 40

                    # x, y성분이 모두 겹칠 때만 겹치며, 일단 이 둘은 독립적임
                    if new_x1 <= old_x2 and new_x2 >= old_x1 and new_y1 <= old_y2 and new_y2 >= old_y1:
                        isStacked = True
                        break

            w.moveObject(w.data.numbers[idx_toMove], new_x1, new_y1)
        
        # 미리 정해 둔 시간이 지나면 출제 상태로 전환
        if timestamp >= w.data.time_end:
            w.setTitle('3을 눌러 주세요!')

            w.data.time_start = timestamp
            w.data.time_end = timestamp + w.data.duration_game
            
            w.data.state = 2
    elif w.data.state == 2:
        # 마우스 버튼을 누른 경우, 3을 눌렀다면 성공, 그렇지 않다면 실패.
        # 두 경우 모두 결과 확인 상태로 전환
        if w.mouse_buttons[1]:
            number = w.getTopObjectAt(w.mouse_position_x, w.mouse_position_y)
            if number == w.data.numbers[3]:
                w.setTitle('적절한 승리 메시지')
                w.recolorObject(w.data.numbers[0], 'gray')
            else:
                w.setTitle('3을 누르지 않았습니다.')
                w.recolorObject(w.data.numbers[0], 'yellow')

            w.data.time_start = timestamp
            w.data.time_end = timestamp + w.data.duration_result

            w.data.state = 3
        # 시간 초과인 경우 실패. 결과 확인 상태로 전환
        elif timestamp >= w.data.time_end:
            w.setTitle('시간 초과입니다.')
            w.recolorObject(w.data.numbers[0], 'red')
            
            w.data.time_start = timestamp
            w.data.time_end = timestamp + w.data.duration_result

            w.data.state = 3
    elif w.data.state == 3:
        # 미리 정해 둔 시간이 지나면 시작 상태로 전환
        if timestamp >= w.data.time_end:
            w.setTitle('다시 시작하려면 엔터 키를 누르세요')
            w.recolorObject(w.data.numbers[0], 'white')
            
            w.hideObject(w.data.numbers[1])
            w.hideObject(w.data.numbers[2])
            w.hideObject(w.data.numbers[3])
            w.hideObject(w.data.numbers[4])
            w.hideObject(w.data.numbers[5])
            
            w.data.state = 0



    # 이번 프레임의 update() 내용물 실행을 끝내기 직전에 state 정보를 빽껍해 두고 있어요.
    w.data.previous_state = w.data.state


w.initialize = initialize
w.update = update

w.start()

