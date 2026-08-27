

"""  STRING SLICING """

sentence = "curso em vídeo python"
""" goes from index 9 to 14 """
print(sentence[9:14])

""" goes from index 9 to 14, skipping two indexes """
print(sentence[9:14:2])

""" starts at index 0 and goes up to 14 """
print(sentence[:14])

""" goes from index 9 to the end """
print(sentence[9:])

""" starts at index 9 and goes to the end, skipping 3 by 3 """
print(sentence[9::3])


""" STRING ANALYSIS """

""" checks the length of the sentence """
len(sentence)

""" counts how many times a certain character appears """
sentence.count('o')

""" counts occurrences within a slice """
sentence.count('o',0,13)

""" returns the index where the substring starts (e.g. 'deo' inside 'video') """
sentence.find('deo')

""" checks whether the word exists in the sentence """
'curso' in sentence



""" TRANSFORMATION """

""" replaces 'python' with 'android' """
sentence.replace('python','android')

""" converts lowercase characters to uppercase """
sentence.upper()

""" converts uppercase characters to lowercase """
sentence.lower()

""" converts all characters to lowercase, keeping only the first one uppercase """
sentence.capitalize()

""" capitalizes each word in the sentence """
sentence.title()

""" removes unnecessary whitespace from both sides """
sentence.strip()

""" removes whitespace only from the right side """
sentence.rstrip()

""" removes whitespace only from the left side """
sentence.lstrip()



""" SPLITTING """
""" splits the sentence by whitespace (each word becomes an item in a new list) """
sentence.split()



""" JOINING """
""" joins the given character between each character of the sentence """
'-'.join(sentence)