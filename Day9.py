from utils import read_file

class Marble:
    def __init__(self, value: int):
        self.value = value
        self.next = None
        self.previous = None

class MarbleMania:
    def __init__(self, line: str):
        pts = line.split(' ')
        self.num_players = int(pts[0])
        self.player = 0
        self.scores = self.num_players*[0]
        self.last_marble = int(pts[6])
        self.marbles = []
        m = Marble(0)
        self.marbles.append(m)
        m.previous = m
        m.next = m
        self.current = m

    def place_marble(self, marble: Marble):
        if marble.value == 1:
            self.marbles.append(marble)
            marble.previous = self.current
            marble.next = self.current
            self.current.next = marble
            self.current.previous = marble
            self.current = marble
        elif marble.value % 23 == 0:
            for i in range(6):
                m = self.current.previous
                self.current = m
            seven_ccw = self.current.previous
            seven_ccw.previous.next = seven_ccw.next
            seven_ccw.next.previous = seven_ccw.previous
            self.marbles.remove(seven_ccw)
            self.scores[self.player] += marble.value + seven_ccw.value
        else:
            self.marbles.append(marble)
            one_cw = self.current.next
            two_cw = self.current.next.next
            marble.previous = one_cw
            marble.next = two_cw
            one_cw.next = marble
            two_cw.previous = marble
            self.current = marble
        self.player = (self.player+1)%self.num_players


if __name__ == '__main__':
    filename = 'input/Day9.txt'
    data = read_file(filename)

    game = MarbleMania(data[0])
    player = 0
    for i in range(1, game.last_marble+1):
        # print(game.player)
        game.place_marble(Marble(i))
        # m = game.current
        # t = [m.value]
        # for i in range(len(game.marbles)-1):
        #     t.append(m.next.value)
        #     m = m.next
        # print(t)

    print(f'The answer to Part 1 is {max(game.scores)}')

    # print(f'The answer to Part 2 is {tree.find_value()}')
