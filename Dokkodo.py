import math
import random
import tkinter
from tkinter import *

""" The Dokkodo is the way of walking alone. """


class Samurai:
    dokkodo = {
        1: 'Accept everything, just the way it is. ',
        2: 'Do not seek pleasure for its own sake.',
        3: 'Do not, under any circumstances, depend on a partial feeling.',
        4: 'Think lightly of yourself and deeply of the world.',
        5: 'Be detached from desire your whole life long.',
        6: 'Do not regret what you have done.',
        7: 'Never be jealous. ',
        8: 'Never let yourself be saddened by a separation. ',
        9: 'Resentment and complaint are appropriate neither for oneself nor others. ',
        10: 'Do not let yourself be guided by the feeling of lust or love. ',
        11: 'In all things, have no preferences. ',
        12: 'Be indifferent to where you live. ',
        13: 'Do not pursue the taste of good food.',
        14: 'Do not hold on to possessions you no longer need. ',
        15: 'Do not act following customary beliefs. ',
        16: 'Do not collect weapons or practice with weapons beyond what is useful. ',
        17: 'Do not fear death. ',
        18: 'Do not seek to possess either goods or fiefs for your old age. ',
        19: 'Respect Buddha and the Gods without counting on their help. ',
        20: 'You may abandon your own body but you must preserve your honor. ',
        21: 'Never stray from the way. ',
        22: 'Whatever happens to you has been waiting to happen since the beginning of time.\n\nThe twining strands of fate wove both of them together, your own existence and the things that happen to you. ',
        23: 'Combat strategy, Heiho, is a way. ',
        24: 'Be islands unto yourself, having no other.',
        25: 'Form is emptiness, emptiness is form. ',
        26: 'Luck is when preparation meets opportunity. '
    }
    dokkodo_length = len(dokkodo)

    def __init__(self, name=None, katanaSkill='expert', archerSkill='deadly'):
        self.name = name
        self.katanaSkill = katanaSkill
        self.archerSkill = archerSkill

    def sayPrinciple(self, principle_number=None):
        if principle_number is None:
            principle_number = random.randint(1, Samurai.dokkodo_length)

        return print(Samurai.dokkodo[principle_number] + '\n')

    def isLeapYear(self, year):
        if (year % 400 == 0) or (year % 4 == 0 and (not year % 100 == 0)):
            return True
        else:
            return False

    def isPrime(self, integer):
        if integer == 2:
            return True
        elif integer > 1:
            for number in range(2, integer):
                # print(f'Checking {number}. Type is {type(number)}')
                if integer % number == 0:
                    print(f'{integer} divides by {number}')
                    return False
            return True
        else:
            print(f'Number should be greater than 1')
            return -1

    def findSqrt(self, numero):
        epsilon = 0.01
        step = epsilon ** 2
        numGuess = 0
        ans = 0.0
        while abs(ans ** 2 - numero) >= epsilon and ans * ans <= numero:
            ans += step
            numGuess += 1
            print(f'Checking answer {ans}\nGuesses are {numGuess}\n')
        if abs(ans ** 2 - numero) >= epsilon:
            print(f'Filed on sqrt of {numero}')
        else:
            print(f"{ans} is a close to qrt of {numero}")

    def isPalindrome(self, message):
        message_list = []
        palindrome_list = []
        for character in message:
            message_list.append(character.lower())
            palindrome_list.insert(0, character.lower())
        palindrome_message = ''
        for character in palindrome_list:
            palindrome_message += character
        print(f'{message} spelled backwards is {palindrome_message}.')
        if not message:
            return False
        elif message_list == palindrome_list:
            return True
        else:
            return False

    def getShuffledCard(self):

        deck = list(range(52))  # creates a list which will be used as deck of cards
        suits = ['Spades', 'Hearts', 'Diamonds', 'Clubs']
        ranks = ['Ace', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King']
        # 52 % 13 will provide the suit. 52 // 13 will provide the rank of the suit
        # 13 is used because every suit has 13 cards

        random.shuffle(deck)
        card = random.randint(0, 51)
        suit = suits[deck[card] // 13]
        rank = ranks[deck[card] % 13]
        return f'{rank} of {suit}'


class Calculator:
    def __init__(self):
        self.window = Tk()  # create window
        self.window.title("Calculation Samurai")  # name on window
        self.window.minsize(400, 200)
        self.musashi = Samurai('musashi', 'legendary', 'legendary')

        # # Adding label
        # frame1 = Frame(self.window)
        # frame1.pack()
        # # print(len(Samurai.dokkodo))  # used for debugging
        # random_number = random.randint(1, len(Samurai.dokkodo))
            # self.result_window = None  # used to track that only 1 answer window is open
            # self.lbl = Label(frame1, text=Samurai.dokkodo[random_number])
            # self.lbl.pack()

        # Add label, entry, button
        frame2 = Frame(self.window)  # create and add a frame to window
        frame2.pack()
        label = Label(frame2, text='Enter text: ')
        self.v1 = StringVar()
        entry = Entry(frame2, textvariable=self.v1)
        # need to create function that will create a window and display answer. Need window, label. See line 112
        bt_is_prime = Button(frame2, text='is prime?', command=lambda: self.prime_answer_window(self.v1.get()))
        bt_is_leap_year = Button(frame2, text='is leap year?',
                                 command=lambda: self.leap_answer_window(self.v1.get()))
        bt_is_palindrome = Button(frame2, text='is palindrome?',
                                  command=lambda: self.palindrome_window(self.v1.get()))
        bt_stoic_quote = Button(frame2, text='Generate stoic wisdom.',
                                command=lambda: self.stoic_quote_window(self.v1.get()))
        # create mainloop
        label.grid(row=1, column=1)
        entry.grid(row=1, column=2)
        bt_is_prime.grid(row=1, column=3)
        bt_is_leap_year.grid(row=1, column=4)
        bt_is_palindrome.grid(row=1, column=5)
        bt_stoic_quote.grid(row=1, column=6)
        self.window.mainloop()

    def stoic_quote_window(self, num):
        try:
            num = int(num)
        except ValueError:
            num = random.randint(1, len(Samurai.dokkodo))
        print(f'num is {num}\n')
        print(f'Generating timeless wisdom...\n')
        if num < 1 or num > len(Samurai.dokkodo):
            num = random.randint(1, len(Samurai.dokkodo))
        dokkodo_quote = Samurai.dokkodo[num]
        answer = tkinter.Toplevel(self.window)
        answer.minsize(400, 200)
        answer.title(f'Stoic Quote')
        tkinter.Label(answer, text=dokkodo_quote).pack(padx=20, pady=20)
        answer.bind("<Button>", lambda event: answer.destroy())
        answer.grab_set()
        answer.focus_set()
        answer.wait_window()

    def prime_answer_window(self, num):
        num = int(num)
        print(f'Checking {num}')
        answer = tkinter.Toplevel(self.window)
        answer.minsize(400, 200)
        answer.title(f'Is {num} prime?')
        if self.musashi.isPrime(num):
            answer_string = f'{num} is a prime number'
        else:
            answer_string = f'{num} is not a prime number.'
        tkinter.Label(answer, text=answer_string).pack(padx=20, pady=20)
        answer.bind("<Button>", lambda event: answer.destroy())  # binds to clicking event to close after click
        answer.grab_set()  # shifts control from main window
        answer.focus_set()
        answer.wait_window()  # Waits for window to be closed

    def leap_answer_window(self, num):
        num = int(num)
        print(f'Checking {num}')
        answer = tkinter.Toplevel(self.window)
        answer.minsize(400, 200)
        answer.title(f'Is {num} a leap year?')
        if self.musashi.isLeapYear(num):
            answer_string = f'{num} is a leap year.'
        else:
            answer_string = f'{num} is not a leap year'

        tkinter.Label(answer, text=answer_string).pack(padx=20, pady=20)
        answer.bind("<Button>", lambda event: answer.destroy())
        answer.grab_set()
        answer.focus_set()
        answer.wait_window()

    def palindrome_window(self, word):
        print(f'Checking {word}')
        answer = tkinter.Toplevel(self.window)
        answer.minsize(400, 200)
        answer.title(f'Is {word} a palindrome?')
        if self.musashi.isPalindrome(word):
            answer_string = f'{word} is a palindrome.'
        else:
            answer_string = f'{word} is not the palindrome!'

        tkinter.Label(answer, text=answer_string).pack(padx=20, pady=20)
        answer.bind("<Button>", lambda event: answer.destroy())
        answer.grab_set()
        answer.focus_set()
        answer.wait_window()

    def generateAnswerWindow(self, calculation):
        pass



# for i in range(100):
#     musashi.sayPrinciple()

# for i in range (1960, 2060):
#     print(f'{i} is a leap year is {musashi.isLeapYear(i)}')

# print(musashi.isPalindrome("tacocat")) #9, 33, 99
# print(musashi.isPrime(-1))
# print(musashi.isPrime(10))
