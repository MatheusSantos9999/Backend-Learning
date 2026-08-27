
""" Converts a number from 0 to 20 into its written-out word form """

number_words = ('zero', 'one', 'two', 'three', 'four','five','six','seven','eight','nine','ten',
                  'eleven','twelve','thirteen','fourteen','fifteen','sixteen',
                  'seventeen','eighteen','nineteen','twenty')


entered_number = int(input('Enter a number between 0 and 20: '))


new_number = ''


for count in range(0, len(number_words)):

    if count == entered_number:

        new_number = number_words[count]


print(f'You entered the number: {new_number}')

