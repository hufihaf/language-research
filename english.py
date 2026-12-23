from pathlib import Path
import numpy as np

# for pronunciations
import nltk
nltk.download("cmudict")
from nltk.corpus import cmudict
pron = cmudict.dict()

# [['HH', 'AH0', 'L', 'OW1'], ['HH', 'EH0', 'L', 'OW1']]

pron["hello"][0]
# ['HH', 'AH0', 'L', 'OW1']

# building vowel dict. each vowel sound is mapped to an array of ten integers 
# (each integer in array represents the amount an emotion is associated with that vowel)
# vowel_frequency is how many times vowel appeared in data. will be used to calculate emotion score later.
#  "a" = "ah" sound
#  "e" = "eh" sound
#  "i" = "ee" sound
#  "o" = "oh" sound
#  "u" = "oo" sound
vowels = {vowel_sound: {"emotion_frequency": np.zeros(10, dtype=int), "vowel_frequency": 0} for vowel_sound in "aeiou"}

path = Path(__file__).resolve().parent / "csv_lexicons" / "English-NRC-EmoLex.csv"

words = np.loadtxt(path, delimiter=",", skiprows=1, usecols=0, dtype=str)
word_emotions = np.loadtxt(path, delimiter=",", skiprows=1, usecols=range(1, 11), dtype=int)


# bring data from csv into 
for i, word in enumerate(words):
    # find pronunciation array of that word
    pron = 
    for sound in pron:
        if sound = "AY":
            sound = "a"
        # ...
        if sound in vowels:
            word_emotion = csv[i][1:] # ten emotion numbers
            word_emotion = np.array(word_emotion)
            vowels[sound]["emotion_frequency"] += word_emotion # add emotion score of word to vowel's total
            vowels[sound]["vowel_frequency"] += 1 # add 1 to total appearances of vowel
           


