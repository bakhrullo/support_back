from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

from support_app.models import Request, Agent, Brand


@receiver(post_save, sender=Request)
def create_user(sender, instance, **kwargs):
    if instance.status:
        agent = Agent(name=instance.name, tg_id=instance.tg_id, region=instance.city)
        agent.save()
        agent.brand.add(instance.brand)
