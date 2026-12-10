"""
Demonstrates string slicing, analysis, transformation, splitting, and joining methods in Python.

Demonstra fatiamento de strings e métodos de análise, transformação, divisão e junção em Python.
"""

# STRING SLICING

sentence = "python video course"

# Goes from index 7 to 12 ('video')
print(sentence[7:12])

# Goes from index 7 to 12, skipping two indexes
print(sentence[7:12:2])

# Starts at index 0 and goes up to 12
print(sentence[:12])

# Goes from index 7 to the end
print(sentence[7:])

# Starts at index 7 and goes to the end, skipping 3 by 3
print(sentence[7::3])


# STRING ANALYSIS

# Checks the length of the sentence
len(sentence)

# Counts how many times a certain character appears
sentence.count('o')

# Counts occurrences within a slice
sentence.count('o', 0, 13)

# Returns the index where the substring starts (e.g. 'deo' inside 'video')
sentence.find('deo')

# Checks whether the word exists in the sentence
'course' in sentence


# TRANSFORMATION

# Replaces 'python' with 'android'
sentence.replace('python', 'android')

# Converts lowercase characters to uppercase
sentence.upper()

# Converts uppercase characters to lowercase
sentence.lower()

# Converts all characters to lowercase, keeping only the first one uppercase
sentence.capitalize()

# Capitalizes each word in the sentence
sentence.title()

# Removes unnecessary whitespace from both sides
sentence.strip()

# Removes whitespace only from the right side
sentence.rstrip()

# Removes whitespace only from the left side
sentence.lstrip()


# SPLITTING

# Splits the sentence by whitespace (each word becomes an item in a new list)
sentence.split()


# JOINING

# Joins the given character between each character of the sentence
'-'.join(sentence)
