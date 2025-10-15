from random import shuffle

suits: tuple = ('Червы', 'Бубны', 'Пики', 'Трефы')
ranks: tuple = ('Двойка', 'Тройка', 'Четвёрка', 'Пятёрка', 'Шестёрка', 'Семёрка', 'Восьмёрка', 'Девятка', 'Десятка', 'Валет',
         'Дама', 'Король', 'Туз')
values: dict = {'Двойка': 2, 'Тройка': 3, 'Четвёрка': 4, 'Пятёрка': 5, 'Шестёрка': 6, 'Семёрка': 7, 'Восьмёрка': 8,
          'Девятка': 9, 'Десятка': 10, 'Валет': 10, 'Дама': 10, 'Король': 10, 'Туз': 11}

playing: bool = True


class Card:
    """ Карта
        Класс Card хранит в себе информацию о карте

    Attributes:
        self.suit str : Масть
        self.rank str : Достоинство

    """
    def __init__(self, suit: str, rank: str) -> None:
        self.suit = suit
        self.rank = rank

    def __str__(self) -> str:
        return self.rank + ' - ' + self.suit


class Deck:
    """ Колода
        Здесь будут храниться 52 объекта card в списке, которые затем можно будет перемешать

    Attributes:
        self.deck list : Лист для хранения объектов card
    """
    def __init__(self) -> None:
        self.deck: list = []
        for suit in suits:
            for rank in ranks:
                self.deck.append(Card(suit, rank))

    def __str__(self) -> str:
        deck_comp: str = ''
        for card in self.deck:
            deck_comp += '\n' + card.__str__()
        return 'В колоде: ' + deck_comp

    def shuffle(self):
        shuffle(self.deck)

    def deal(self) -> str:
        single_card: str = self.deck.pop()
        return single_card


# test_deck = Deck()
# print(test_deck)
# print('-------------')
# test_deck.shuffle()
# print(test_deck)

class Hand:
    """Рука
        Здесь хранятся карты которые в руке во время игры, а так же их значения, так же здесь
        идет корректировка тузов

        Attributes:
            self.cards list : Здесь находятся 2 карты, которые в руке
            self.value int : Подсчёт значений этих карт
            self.aces int : Счётчик тузов

    """
    def __init__(self) -> None:
        self.cards: list = []
        self.value: int = 0
        self.aces: int = 0

    def add_card(self, card):
        self.cards.append(card)
        self.value += values[card.rank]
        if card.rank == 'Туз':
            self.aces += 1

    def adjust_for_ace(self):
        while self.value > 21 and self.aces:
            self.value -= 10
            self.aces -= 1


# test_deck = Deck()
# test_deck.shuffle()
# test_player = Hand()
# test_player.add_card(test_deck.deal())
# test_player.add_card(test_deck.deal())
# print(test_player.value)
# for card in test_player.cards:
#     print(card)

class Chips:
    """ Фишки
        Здесь хранятся фишки игрока, а так же его ставка
        идёт подсчёт при выигрыше или проигрыше

        Attributes:
            self.total int : 100
            self.bet int : 0
    """
    def __init__(self) -> None:
        self.total: int = 100
        self.bet: int = 0

    def win_bet(self) :
        self.total += self.bet

    def lose_bet(self):
        self.total -= self.bet


def take_bet(chips):
    """
    Функция спрашивает ставку игрока
    :param chips:
    :return:
    """
    while True:
        try:
            chips.bet = int(input('Ваша ставка: '))
        except ValueError:
            print('Ставка должна быть числом')
        else:
            if chips.bet > chips.total:
                print('Ваша ставка не должна превышать ', chips.total)
            else:
                break


def hit(deck, hand):
    """
    Функция в которой игрок берёт доп карты
    :param deck:
    :param hand:
    :return:
    """
    hand.add_card(deck.deal())
    hand.adjust_for_ace()


def hit_or_stand(deck, hand):
    """
    Функция, которая предлагает игроку взять доп. Карты или предлагает остаться при текущих
    :param deck:
    :param hand:
    :return:
    """
    global playing
    while True:

        flag: str = input('Хотите ли вы взять доп. карту? (hit) или остаться с тем что есть (stand): ')

        if flag.lower() == 'hit':
            hit(deck, hand)
        elif flag.lower() == 'stand':
            print('Вы остались со совими картами, ход дилера')
            playing = False
        else:
            print('Извините, попробуйте снова.')
            continue
        break


def show_some(player, dealer):
    """
    Функция, которая показывает не все карты
    :param player:
    :param dealer:
    :return:
    """
    print('\nКарты дилера')
    print(' <Карты скрыта>')
    print('', dealer.cards[1])
    print('\nВаши карты: ', *player.cards, sep='\n')


def show_all(player, dealer):
    """
    Функция, которая показывает все карты
    :param player:
    :param dealer:
    :return:
    """
    print('\nКарты дмлера: ', *dealer.cards, sep='\n')
    print('Карты дилера: ', dealer.value)
    print('\nВаши карты: ', *player.cards, sep='\n')
    print('Ваши карты: ', player.value)


def player_buts(chips):
    print('Игрок превысил 21!')
    chips.lose_bet()


def player_win(chips):
    print('Вы выиграли!')
    chips.win_bet()


def dealer_buts(chips):
    print('Дилер превысил 21!')
    chips.win_bet()


def dealer_win(chips):
    print('Дилер победил!')
    chips.lose_bet()


def draw():
    print('Ничья!')

while True:
    print('''
    Добро пожаловать в игру Блэкджек! Нужно постараться приблизиться к числу 21 ближе чем дилер не превышая число 21.\n
    Дилер берёт доп. карты пока не превысит сумму больше 17. Туз считается как 1 или 11
    ''')

    deck = Deck()
    deck.shuffle()

    player_hand = Hand()
    player_hand.add_card(deck.deal())
    player_hand.add_card(deck.deal())

    dealer_hand = Hand()
    dealer_hand.add_card(deck.deal())
    dealer_hand.add_card(deck.deal())

    player_chips = Chips()

    take_bet(player_chips)

    show_some(player_hand, dealer_hand)
    print(player_hand.value)

    while playing:
        hit_or_stand(deck, player_hand)

        show_some(player_hand, dealer_hand)
        print(player_hand.value)

        if player_hand.value > 21:
            player_buts(player_chips)
            break
    if player_hand.value <= 21:

        while dealer_hand.value < 17:
            hit(deck, dealer_hand)

        show_all(player_hand, dealer_hand)

        if dealer_hand.value > 21:
            dealer_buts(player_chips)
        elif dealer_hand.value > player_hand.value:
            dealer_win(player_chips)
        elif dealer_hand.value < player_hand.value:
            player_win(player_chips)
        else:
            draw()
    print('\nСумма фишек игрока = ', player_chips.total)

    new_game: str = input('Хотители вы сыграть в игру снова(yes/no): ')
    if new_game == 'yes':
        playing = True
        continue
    else:
        print('Спасибо за игру!')
        break