""" Counts occurrences of the letter "a" and finds its first and last position in the sentence """

sentence = input('Enter a sentence: ').lower().strip()


print(f'The letter a appears: {sentence.count("a")} times')

print(f'The letter a first appeared in the sentence at position: {sentence.find("a")+1} ')

print(f'The letter a last appeared in the sentence at position: {sentence.rfind("a")+1}')