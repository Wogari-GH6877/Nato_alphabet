import pandas

data=pandas.read_csv("nato_phonetic_alphabet.csv")

alp_dic={row.letter: row.code for (index,row) in data.iterrows()}

user_input=input("Enter a Word : ").upper()

out_put=[alp_dic[letter] for letter in user_input]

print(out_put)