from pathlib import Path
import numpy as np

# for pronunciations
import nltk
nltk.download("cmudict")
from nltk.corpus import cmudict
prons = cmudict.dict()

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


# dict to help change cmudict sounds to our vowels
to_letter = {
    "AA": "a",  # hot
    "AO": "a",  # dog
    "EH": "e",  # bed
    "IY": "i",  # me
    "OW": "o",  # go
    "UW": "u",  # rude
}

# takes array of sounds in word and returns only the first vowel, otherwise 0
def get_first_vowel(pron):
    for sound in pron:
        sound = sound.rstrip("012") # "OW1" -> "OW"
        if sound in to_letter:
            return to_letter[sound]
    return None


# bring data from csv into 
for i, word in enumerate(words):
    # find pronunciation array of that word
    if word.lower() in prons:
        pron = prons[word.lower()][0] # multiple pronunciations of a word. pick first one
    else: # if word not found, skip to next one
        continue

    # get first vowel, if not there then continue to next word
    vowel = get_first_vowel(pron)
    if not vowel:
        continue 

    # update the values in the vowel dict
    word_emotion = word_emotions[i] # ten emotion numbers
    word_emotion = np.array(word_emotion)
    vowels[vowel]["emotion_frequency"] += word_emotion # add emotion score of word to vowel's total
    vowels[vowel]["vowel_frequency"] += 1 # add 1 to total appearances of vowel

# dictionary built, now manipulate data and output
vowel_data = {vowel_sound: [0.0] * 10 for vowel_sound in "aeiou"}
for vowel in vowels:
    for i in range(10):
        vowel_data[vowel][i] = vowels[vowel]["emotion_frequency"][i] / vowels[vowel]["vowel_frequency"]

print(vowel_data)
           


