import random
import string

def establish_answer():
    with open("Wordle.txt", 'r') as external_file:
        possible_answers = [line.rstrip() for line in external_file]

    possible_answers_trimmed = validate_external_file_contents(possible_answers)
    possible_answer_index = random.randint(0, len(possible_answers_trimmed)-1)
    answer = possible_answers_trimmed[possible_answer_index]
    answer = answer.upper()
    answer_as_list = list(answer)
    print(f"The answer is {len(answer_as_list)} characters long.")
    return answer_as_list

def validate_external_file_contents(possible_answers: list):
    possible_answers_trimmed = possible_answers[:]
    for element in possible_answers:
        if not element.isalpha():
            possible_answers_trimmed.remove(element)
    return possible_answers_trimmed

def get_player_guess(player_guess: str):
    player_guess = player_guess.upper()
    player_guess_as_list = list(player_guess)
    return player_guess_as_list

def compare_guess_and_answer(guess_list: list, answer_list: list):
    RESET = "\033[0m"

    print(" ".join(guess_list))
    for index, char in enumerate(guess_list):
        if char == answer_list[index]:
            print("\033[42m" + ' ' + RESET, end=" ")
        elif char in answer_list:
            print("\033[43m" + ' ' + RESET, end=" ")
        else:
            #print('R', end="")
            print("\033[41m" + ' ' + RESET, end=" ")
    print('\n-------------------------------')

def display_available_letters(remaining_letters: list, guess_list: list, answer_list: list):
    for char in guess_list:
        if char not in answer_list:
            remaining_letters = remaining_letters.replace(char, " ")
    return remaining_letters

def main():
    answer_as_list = establish_answer()
    counter = 0
    remaining_letters = string.ascii_uppercase

    while counter < 5:
        player_guess = input('Input your guess: ')

        if len(player_guess) != len(answer_as_list):
            print(f'Your guess must be {len(answer_as_list)} characters long')
            continue

        player_guess_as_list = get_player_guess(player_guess)
        compare_guess_and_answer(player_guess_as_list,answer_as_list)

        if player_guess_as_list == answer_as_list:
            print(f'You guessed correctly!')
            break

        else:
            counter += 1
            if counter == 4:
                print(f"You have {5 - counter} guess left")
            else:
                print(f"You have {5 - counter} guesses left")

            remaining_letters = display_available_letters(remaining_letters, player_guess_as_list, answer_as_list)
            print(remaining_letters)

    else:
        print(f"\nYou have run out of guesses, the correct answer was {"".join(answer_as_list)}")

main()
