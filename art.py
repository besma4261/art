import ascii_magic

output = ascii_magic.from_image("pic.jpg")
output.to_terminal(columns=120,char="become ")
