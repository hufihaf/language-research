# script to dynamically take lexicons in lexicons directory and format them.
# changes from txt to csv, removes english column, replaces column with language column.
# also makes an english csv
from pathlib import Path
import pandas as pd

# useful globals
EMOTIONS = ["anger", "anticipation", "disgust", "fear", "joy", "negative", "poitive", "sadness", "surprise", "trust"]

# find lexicons
txt_lexicons_directory = Path(__file__).resolve().parent / "txt_lexicons" # getting absolute path to lexicons regardless of system runnign script
txt_lexicon_paths = sorted(txt_lexicons_directory.glob("*.txt")) # matches all txts
if not txt_lexicon_paths:
    raise FileNotFoundError(f"No .txt files found in {txt_lexicons_directory}")

# create csv's with desired format: word, emotions. no english translation
csv_lexicon_directory = Path(__file__).resolve().parent / "csv_lexicons"
csv_lexicon_directory.mkdir(exist_ok=True) # make it if it isnt there
for path in txt_lexicon_paths:
    # txt into pandas dataframe
    df = pd.read_csv(path,
                     sep="\t",
                     keep_default_na=False,
                     dtype=str
    )
    
    # english is always first, language is always last. 
    first_col = df.columns[0]
    last_col = df.columns[-1] 

    df[first_col] = df[last_col] # make the first column the lang
    df = df.drop(columns=last_col) # drop the last column
    df = df.rename(columns={first_col: "word"}) # change label

    # some translations hold several words separated by commas ("upotpuniti, dopuna").
    # np.loadtxt in the language scripts can't read those quoted fields, so drop the rows.
    multi_word = df["word"].str.contains(",")
    df = df[~multi_word]

    # renaming to csv and outputting to csv dir
    out_path = csv_lexicon_directory / f"{path.stem}.csv"
    df.to_csv(out_path, index=False, encoding="utf-8")
    print(f"{path.name} -> {out_path.name} (dropped {multi_word.sum()} multi-word rows)")

# make english csv
english_df = pd.read_csv(txt_lexicon_paths[0], # any file works, so using first one
                         sep="\t",
                         keep_default_na=False,
                         dtype=str
)
english_df = english_df.drop(columns=english_df.columns[-1]) # drop translation column
english_df = english_df.rename(columns={english_df.columns[0]: "word"}) # same label as the others

english_out = csv_lexicon_directory / "English-NRC-EmoLex.csv"
english_df.to_csv(english_out, index=False, encoding="utf-8")
print(f"English file == {english_out.name}")