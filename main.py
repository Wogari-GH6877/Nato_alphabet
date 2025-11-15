import pandas

data=pandas.read_csv("nato_phonetic_alphabet.csv")

alp_dic={row.letter: row.code for (index,row) in data.iterrows()}

iscorrect=True

while iscorrect:
    user_input=input("Enter a Word : ").upper()

    try:

        out_put=[alp_dic[letter] for letter in user_input]
    except KeyError:
        print("Sorry,only letters in alphabets please:")
    else:
        print(out_put)
        iscorrect=False


