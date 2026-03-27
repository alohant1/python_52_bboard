
from django.contrib.auth.models import User, AbstractUser
from django.contrib.contenttypes.fields import GenericForeignKey, GenericRelation
from django.contrib.contenttypes.models import ContentType
from django.core import validators
from django.db import models
from django.db.models import CASCADE

from bboard.models import get_timestamp_path


class UsefulQuerySet(models.QuerySet):
    def order_by_bb_count(self):
        return super().order_by('-use_level')


class UsefulManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(role="UE")

    def order_by_bb_count(self):
        return UsefulQuerySet(self.model, using=self._db)


class UselessManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(role="US")




class AppUser(models.Model):
    is_activated = models.BooleanField(
        default=False,
    )

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
    )

    def __str__(self):
        return f'{self.user}'


class Spare(models.Model):
    name = models.CharField(max_length=30)
    use_level = models.IntegerField(null=True, blank=True)

    notes = GenericRelation('Note' ,related_query_name='spare')
    role = models.CharField(max_length=2, default='UE', choices={"UE": ("Полезная"), "US": ("Бесполезная")})

    def __str__(self):
        return f'{self.name}'

    objects = models.Manager()
    useful = UsefulManager()
    useless = UselessManager()


class Machine(models.Model):
    name = models.CharField(max_length=30)
    spares = models.ManyToManyField(Spare, through='Kit',
                                    through_fields=('machine', 'spare'))


    notes = GenericRelation('Note' ,related_query_name='machine')

    def __str__(self):
        return f'{self.name}'


class Kit(models.Model):
    machine = models.ForeignKey(Machine, on_delete=CASCADE)
    spare = models.ForeignKey(Spare, on_delete=CASCADE)
    count = models.IntegerField()


class Note(models.Model):
    content = models.TextField()
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey(ct_field='content_type',
                                       fk_field='object_id')


# class Message(models.Model):
#     content = models.TextField()
#     published = models.DateTimeField(auto_now_add=True, db_index=True)
#     name = models.CharField(max_length=20)
#     email = models.EmailField()
#
#     class Meta:
#         abstract = True
#         ordering = ['-published']
#
#
# class PrivateMessage(Message):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     message = models.OneToOneField(Message, on_delete=models.CASCADE, parent_link=True)
#     name = models.CharField(max_length=40)
#     email = None
#
#     class Meta:
#         ordering = ['order', 'name']

class Img(models.Model):
    img = models.ImageField(
        verbose_name='Изображение',
        upload_to=get_timestamp_path,
    )

    desc = models.TextField(
        verbose_name='Описание',
    )

    class Meta:
        verbose_name = 'Изображение'
        verbose_name_plural = 'Изображения'


class Whatever(models.Model):
    name = models.CharField(max_length=60, verbose_name='Название')
    number = models.PositiveSmallIntegerField(verbose_name='Малые положительные числа')
    machine = models.ForeignKey('Machine', on_delete=models.PROTECT, verbose_name='Machine')
    funny_words = models.CharField(max_length=60, verbose_name='Слова')
    unfunny_words = models.CharField(max_length=60, verbose_name='Неинтересные слова')


class Profile(models.Model):
    phone = models.CharField(max_length=20)
    user = models.OneToOneField(User, on_delete=models.CASCADE)


# class AdvUser(AbstractUser):
#     phone = models.CharField(max_length=20)
#
# class AdvUser(AbstractUser):
#     phone = models.CharField(max_length=20)
#
#     class Meta:
#         proxy = True
