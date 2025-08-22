import smtplib as s


#Correct SMTP server
ob=s.SMTP("smtp.gmail.com", 587)
ob.ehlo()
ob.starttls()

#login with sender email and app password
ob.login("hassanuzair845@gmail.com", "uspqydmprrmppjco")

#Email content
subject="Testing Email through Python"

body="""Hello,

This is a test email sent to multiple recipients at once using Python and SMTP.
Feel free to ignore this message. We are just testing our email-sending system.

Thanks,
Python Developer"""

message="subject: {} \n\n {}".format(subject,body)

#Correct recipient list with commas

listaddress=["recipient1@example.com", "recipient2@example.com", "recipient3@example.com",
    "recipient4@example.com", "recipient5@example.com", "recipient6@example.com",
    "recipient7@example.com", "recipient8@example.com", "recipient9@example.com",
    "recipient10@example.com", "recipient11@example.com", "recipient12@example.com",
    "recipient13@example.com", "recipient14@example.com", "recipient15@example.com",
    "recipient16@example.com", "recipient17@example.com", "recipient18@example.com",
    "recipient19@example.com", "recipient20@example.com"]


#Send email to all recipients
ob.sendmail("hassanuzair845@gmail.com", listaddress, message)

print("email sent Suceesfully")


#Close connection
ob.quit()