from csv import Error

from celery import shared_task
from time import sleep

@shared_task
def download():
    print("Запуск...")
    sleep(20)
    raise Error
    print("Успешно")
    return "OK"


from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings


@shared_task
def notify_new_product(product_title, owner_email):
    send_mail(
        subject='Новый товар добавлен',
        message=f'Товар "{product_title}" добавлен пользователем {owner_email}',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=['admin@shop-api.local'],
    )


from django.db.models import Avg
from product.models import Product


@shared_task
def recalculate_average_rating(product_id):
    product = Product.objects.get(id=product_id)
    avg = product.reviews.aggregate(Avg('stars'))['stars__avg'] or 0
    product.average_rating = round(avg, 2)
    product.save(update_fields=['average_rating'])
    return f'Товар {product_id}: новый рейтинг {product.average_rating}'