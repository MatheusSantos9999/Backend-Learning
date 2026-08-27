""" Finds and displays the vowels contained in each word of a tuple """

word_tuple = ('learn', 'code','language','python',
                  'course', 'free', 'study', 'practice', 
                  'work', 'market', 'developer', 'future')

vowels = 'aeiou'


for word in word_tuple:
   
    print(f'\nIn the word "{word}" we have: ', end='')

    for letter in word:
 
        if letter in vowels:
           
            print(letter, end=' ')




