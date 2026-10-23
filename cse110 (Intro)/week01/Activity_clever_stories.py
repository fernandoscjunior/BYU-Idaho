# My first program at BYU-Idaho, it asks for some input and turns it into a pre-made story
#I added a bonus object and verb and also an end to the story

print("Please enter the following:\n")
adj = input("Adjective: ")
animal = input("Animal: ")
verb = input("Verb: ")
exclamation = input("Exclamation: ")
verb2 = input("Verb: ")
verb3 = input("Verb: ")
obj = input("Object: ")
verb4 = input("Verb: ")

print("This is your story:\n")
print(f"The other day, I was really in trouble. It all started when I saw a very {adj} {animal} {verb} down the hallway. {exclamation.title()}! I yelled. But all I could think to do was to {verb2} over and over. Miraculously, that caused it to stop, but not before it tried to {verb3} right in front of my family. My wife grabbed a {obj} and throwed it at the {animal}, but it dodged and {verb4} away." )
