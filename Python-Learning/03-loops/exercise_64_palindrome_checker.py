""" Checks whether a word or phrase is a palindrome """

sentence = input('Enter a word or phrase: ').replace(" ","").lower()

reversed_sentence = ''


for letter in sentence:

    
    reversed_sentence = letter + reversed_sentence


if sentence == reversed_sentence:
    print('It is a palindrome')
else:
    print('It is not a palindrome')