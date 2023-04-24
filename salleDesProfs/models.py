from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager


class Address(models.Model):
    region = models.CharField(max_length=100)
    ville = models.CharField(max_length=100)
    quartier = models.CharField(max_length=100)
    
class Coordinates(models.Model):
    latitude = models.FloatField()
    longitude = models.FloatField()


class ProfessorManager(BaseUserManager):
    def create_user(self, username, password=None, **kwargs):
        if not username:
            raise ValueError('Username field is required')
        professor = self.model(
            username=username,
            **kwargs,
        )
        professor.set_password(password)
        professor.save(using=self._db)
        return professor

    def create_superuser(self, username, password=None, **kwargs):
        professor = self.create_user(
            username=username,
            password=password,
            **kwargs,
        )
        professor.is_admin = True
        professor.save(using=self._db)
        return professor    


class Professor(AbstractBaseUser):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(null=True, blank=True)
    username = models.CharField(max_length=15, unique=True)
    address = models.OneToOneField(Address, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)
    is_available = models.BooleanField(default=False)
    current_title = models.CharField(max_length=100, blank=True, null=True, default=None)
    registration_date = models.DateField(auto_now_add=True)
    is_identified = models.BooleanField(default=False)
    is_teacher_pro = models.BooleanField(default=False)
    parcours = models.CharField(max_length=100, blank=True, null=True, default=None)
    coordinates = models.OneToOneField(Coordinates, on_delete=models.CASCADE, null=True, blank=True)

    objects = ProfessorManager()

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['first_name', 'last_name', 'address']

    def __str__(self):
        return f'{self.first_name} {self.last_name}'

    def has_perm(self, perm, obj=None):
        return True

    def has_module_perms(self, app_label):
        return True

    @property
    def is_staff(self):
        return self.is_admin


class Cours(models.Model):
    mensualite = models.CharField(max_length=100)
    visibilite = models.BooleanField(default=True)
    champsToutLesEnfants = models.BooleanField(default=False)
    plan = models.CharField(max_length=100)
    professor = models.ForeignKey('Professor', on_delete=models.CASCADE, related_name='cours', blank=True)
