fname = input("What's your fist name? ")
lname = input("What's your last name? ")
email = input("Email: ")
phone = input("Phone number: ")
job = input("What's your job title? ")
id_number = input("Type your ID number: ")

lnamecap = lname.upper()
jobcap = job.title()
emailcap = email.lower()

print(f"""
The ID card is:
----------------------------------------
{lnamecap}, {fname}
{jobcap}
ID:{id_number}

{emailcap}
{phone}
----------------------------------------

""")