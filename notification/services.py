# import notification
# from .models import Notification
# from django.core.mail import send_mail
#
#
# def create_notification(user):
#     Notification.objects.create(
#         user=user,
#         message = f"""Hi {user.first_name} Welcome to QuickPay!\n
#         Your wallet number is: {user.wallet.wallet_number}
#         Your alternate wallet number is: {user.wallet.account_number}
#
# """,
#
#     )
#
#     send_mail(
#         subject = "Welcome to QuickPay!",
#         message = notification.message,
#         from_email= '',
#         recipient_list=[user.email],
#         fail_silently=True,
#     )
#
#     notification.is_read = True
#     notification.save()


from .models import Notification
from django.core.mail import send_mail


def create_notification(user):
    notif = Notification.objects.create(
        wallet=user.wallet.wallet_number,
        # user=user,
        message=f"""
        Hi {user.first_name} Welcome to QuickPay!\n 
        Your wallet number is: {user.wallet.wallet_number}
        Your alternate wallet number is: {user.wallet.account_number}
        
        Thank you for Choosing QuickPay!
""",
        event_type='USER_WALLET_CREATED;',
    )

    send_mail(
        subject="Welcome to QuickPay!",
        message=notif.message,
        from_email='',
        recipient_list=[user.email],
        fail_silently=True,
    )

    notif.is_read = True
    notif.save()