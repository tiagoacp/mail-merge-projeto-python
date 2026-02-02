
with open("./Input/Letters/Starting_letter.txt") as invited:
    start_invited = invited.read()


with open("./Input/Names/invited_names.txt", "r") as name:
    list_names = name.readlines()


for names in list_names:
    stripped_name = names.strip()
    new_mail = start_invited.replace("[name]", stripped_name)
    with open(f"./Output/ReadyToSend/mail_for_{stripped_name}.txt", "w") as saved:
        saved.write(new_mail)
