import unittest,os
from unittest.mock import MagicMock,patch
from mailer import send_mail
class SMTPBehavior(unittest.TestCase):
 def test_preview_and_tls(self):
  factory=MagicMock();send_mail('reader@example.com','Test','Fixture',smtp=factory);factory.assert_not_called()
  with patch.dict(os.environ,{'SMTP_FROM':'sender@example.com','SMTP_HOST':'smtp.example.com','SMTP_USER':'user','SMTP_PASSWORD':'fixture'}):send_mail('reader@example.com','Test','Fixture',True,smtp=factory)
  connection=factory.return_value.__enter__.return_value;connection.starttls.assert_called_once();connection.login.assert_called_once_with('user','fixture');connection.send_message.assert_called_once()
