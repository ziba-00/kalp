from datetime import datetime

class Message:
    def __init__(self, content, timestamp):
        self.content = content
        self.timestamp = timestamp

class EmailMessage(Message):
    def __init__(self, content, timestamp, recipient, subject):
        super().__init__(content, timestamp)
        self.recipient = recipient
        self.subject = subject

    def send_email(self):
        print(f"{self.subject}, Sent to {self.recipient}")

class SMSMessage(Message):
    def __init__(self, content, timestamp, phone_number):
        super().__init__(content, timestamp)
        self.phone_number = phone_number

    def send_sms(self):
        print(f"SMS {self.phone_number} numarasina gonderildi ")

email1 = EmailMessage("Hello, your invoice is attached.", datetime.now(),
                       "user1@example.com", "Invoice Info")
email2 = EmailMessage("Meeting tomorrow at 10 AM.", datetime.now(),
                      "user2@example.com","Meeting Reminder")

sms1 = SMSMessage("Your code is 123456",
                  datetime.now(),
                 "+996707302423")

email1.send_email()
email2.send_email()
sms1.send_sms()