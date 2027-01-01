from pathlib import Path
import numpy as np

# building vowel dict. each vowel sound is mapped to an array of ten integers 
# (each integer in array represents the amount an emotion is associated with that vowel)
# vowel_frequency is how many times vowel appeared in data. will be used to calculate emotion score later.
#  "a" = "ah" sound
#  "e" = "eh" sound
#  "i" = "ee" sound
#  "o" = "oh" sound
#  "u" = "oo" sound
vowels = {vowel_sound: {"emotion_frequency": np.zeros(10, dtype=int), "vowel_frequency": 0} for vowel_sound in "aeiou"}

path = Path(__file__).resolve().parent.parent / "csv_lexicons" / "Italian-NRC-EmoLex.csv"

words = np.loadtxt(path, delimiter=",", skiprows=1, usecols=0, dtype=str)
word_emotions = np.loadtxt(path, delimiter=",", skiprows=1, usecols=range(1, 11), dtype=int)


# dict that maps vowels to spellings that produce that vowel sound in the language
vowel_sound_spellings = {
    "a": ["a", "à", "ia", "ua", "ià", "uà"],             # casa, ciao
    "e": ["e", "è", "é", "ie", "ue", "iè", "ué"],        # bene, piede
    "i": ["i", "ì", "ui"],                               # vino
    "o": ["o", "ò", "io", "uo", "iò", "uò"],             # sole, uomo
    "u": ["u", "ù", "iu", "iù"]                          # luna, più
}

# takes word and returns only the first vowel sound, otherwise None
# SUPER INNEFICIENT I KNOW
def get_first_vowel(word):
    for i in range(len(word)):
        slice = word[:i]
        for sound in vowel_sound_spellings:
            for spelling in sound:
                if spelling in slice:
                    return sound
    return None

# bring data from csv into 
for i, word in enumerate(words):

    # get first vowel, if not there then continue to next word
    vowel = get_first_vowel(word)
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
