from colorama import init
from rich import print
from rich.console import Console

def op_2():
      console.print(f'You hid in the nearby bush \nbut there was a wolf hiding there \nand as soon as it saw you, it attacked you \nYou are eliminated \nGame Over 😭', style='bold bright_yellow')

def op_3_2():
      console.print(f'If you move towards the light \nthe light slowly starts to grow \nand you reach the bank of a river.\nThe light was coming from \nthe middle of the river. What will you do now?', style='bold bright_cyan')
      console.print(f'1 : Swim towards the light?\n2 : Run away from there?', style='bold bright_yellow')
      ac = int(input('Ans Only [1 / 2] : '))
      if ac == 2:
            console.print(f'You try to escape.\nBut then you stepped into mud \nyou are eliminated 💀 \nGAME OVER 😭', style='bold bright_yellow')
      if ac == 1:
            console.print(f'You start swimming towards the light.\nAs you try to reach it, your sleep breaks.\nAnd you realize all of this \nwas just a dream 😹😹')

def op_3():
      console.print(f'You quickly climbed a nearby tree \nand started looking around.\nSome light was visible from a distance.\nWhat will you do?', style='bold bright_cyan')
      console.print('1 : Stay hidden in the tree?\n2 : Move towards the light?', style='bold bright_yellow')
      an = int(input('Ans Only [1 / 2] : '))
      if an == 2:
            op_3_2()
      elif an == 1:
            console.print(f'You decide to stay hidden in the tree.\nAfter a long time, a branch suddenly breaks \nand you fall. Oops, you are eliminated 💀 \nGAME OVER 😭', style='bold bright_yellow')


init()
console = Console()
console.print('Welcome to the game. By choosing options,\n🎮 you can advance your story.🎮', style='bold bright_yellow', justify='center')
print('')
console.print("█" * 43, style='red')
print('')

while True:  # Main loop for "play again"
    while True:  # Inner game loop
        console.print(f"""You open your eyes and see that you are lying \nin an unknown forest.
Darkness surrounds you, moonlight filters through the leaves.
Cold wind is blowing, and strange sounds are coming from afar.
It seems like someone or something is approaching you.""", style='bold bright_cyan')

        console.print(f"""What will you do?\n1. Walk forward carefully.\n2. Hide in the nearby thick bushes.\n3. Climb a nearby tree to look around.""", style='bold bright_yellow')

        ans = int(input('Ans only [1 , 2 , 3] : '))
        console.print('═══════════════════════════════════════════', style='bold bright_red')
        if ans == 2:
              op_2()
              break
        elif ans == 3:
              op_3()
              break

        if ans == 1:
            console.print(f"""You start walking carefully forward.
Dry leaves crunch under your feet, eerie silence all around.
Suddenly, you see an old wooden hut in the darkness ahead.
The door is half-open, soft light is coming from inside.

What will you do?
1. Enter the hut.
2. Look for another path beside the hut.
3. Stand still and listen to the surroundings.""", style='bold bright_cyan')

            answ = int(input('Ans only [1 , 2 , 3] : '))
            console.print('═════════════════════════════════════════', style='bold bright_red')

            if answ == 3:
                console.print('You stand still, trying to listen.\nUnfortunately, a tiger was hiding in the bushes \nand it attacks you.\nYou are eliminated \nGame Over 😭', style='bold bright_yellow')
                break

            if answ == 2:
                console.print(f'You look for another path beside the hut, but find none.\nThen a tiger comes and attacks you.\nYou are eliminated \nGame Over', style='bold bright_yellow')
                break

            if answ == 1:
                console.print(f"""You slowly push the door and enter the hut.
Inside, there is a strange smell, dusty furniture, and a faint lantern light.
Stacks of old books, some scraps on the table.
It seems someone was here recently.

Suddenly, a strange shadow moves in a corner.
Your heart beats rapidly.

What will you do?
1. Take the lantern and move towards the shadow.
2. Quickly run outside.
3. Hide in a corner of the room.""", style='bold bright_cyan')

                answe = int(input('Ans Only [1 , 2 , 3] : '))
                console.print('═════════════════════════════════════════', style='bold bright_red')

                if answe == 1:
                    console.print(f"""You take the lantern and move towards the shadow.
Suddenly, the old floorboard breaks.
You lose balance and fall through the gap.
The back door is far away, and dust fills the air.

😢 Unfortunately, you are injured and fall into darkness.
Game Over.
Let's play again""", style='bold bright_yellow')
                    console.print("█" * 43, style='red')
                    print('')
                    break

                elif answe == 2:
                    console.print(f"""You suddenly run towards the door.
The old door is so stuck that it breaks with force.
Outside, you run but get entangled in shrubs and branches.
Suddenly, a ferocious roar comes from deep in the forest, and in seconds, sharp eyes surround you.
You try to escape, but the creature is too fast…
😢 You perish in the dark forest.
Game Over.
Let's play again""", style='bold bright_green')
                    console.print("█" * 43, style='red')
                    print('')
                    break

                elif answe == 3:
                    console.print(f'You quickly hide in a corner of the room.\nYou look around 👀. Distorted pictures on the wall, weird paintings made of skins. Your heart beats fast. When you look through the window 👀, \nyour body turns cold. There is a black shadow staring at you.\nIt starts coming towards you. You don’t know what to do.\nIt says "Come to me".\nWhat will you do?', style='bold bright_cyan')

                    console.print('1 : Try to run away \n2 : Throw a knife at it?', style='bold bright_yellow')
                    c = int(console.input('Ans Only [1 / 2] : '))
                    console.print('═════════════════════════════════════════', style='bold bright_red')

                    if c == 1:
                        console.print('You try to escape but the shadow attacks you.\nYou are eliminated. Game Over', style='bold bright_green')
                        console.print("█" * 43, style='red')
                        print('')
                        break

                    elif c == 2:
                        console.print(f'You throw the knife at the shadow \nand it vanishes into the air.\nYou are in panic, quickly run outside.\nWhen you look up at the sky, it is completely red.\nYou keep walking straight.\nAt a distance, you feel someone is following you.\nYou run fast and suddenly fall into a hole.\nThen you wake up 😹😹. You realize it was all a nightmare.', style='bold bright_cyan')
                        console.print("█" * 43, style='red')
                        print('')
                        break

    # Ask if player wants to play again
    inp = input('Do you want to play again? [Yes / No] : ')
    if inp.lower() != 'yes':
        console.print("Thanks for playing! Goodbye 😎", style='bold bright_cyan')
        break  # Break main loop -> exit game