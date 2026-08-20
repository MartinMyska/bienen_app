import uuid

from django.conf import settings
from django.db import models


class Apiary(models.Model):
    name = models.CharField(max_length=100)
    location = models.TextField(blank=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'apiaries'

    def __str__(self):
        return self.name


class ApiaryMembership(models.Model):
    class Role(models.TextChoices):
        OWNER = 'owner', 'Owner'
        EDITOR = 'editor', 'Editor'
        VIEWER = 'viewer', 'Viewer'

    apiary = models.ForeignKey(Apiary, on_delete=models.CASCADE, related_name='memberships')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='apiary_memberships')
    role = models.CharField(max_length=10, choices=Role.choices)
    invited_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='sent_memberships',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('apiary', 'user')

    def __str__(self):
        return f"{self.user} — {self.apiary} ({self.role})"


class ApiaryInvitation(models.Model):
    class Role(models.TextChoices):
        EDITOR = 'editor', 'Editor'
        VIEWER = 'viewer', 'Viewer'

    apiary = models.ForeignKey(Apiary, on_delete=models.CASCADE, related_name='invitations')
    invited_email = models.EmailField()
    role = models.CharField(max_length=10, choices=Role.choices)
    token = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    invited_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='issued_invitations')
    expires_at = models.DateTimeField()
    accepted_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Invitation for {self.invited_email} → {self.apiary}"


class ApiaryNote(models.Model):
    apiary = models.ForeignKey(Apiary, on_delete=models.CASCADE, null=True, blank=True, related_name='apiary_notes')
    hive = models.ForeignKey('hive.Hive', on_delete=models.SET_NULL, null=True, blank=True, related_name='apiary_notes')
    date = models.DateField()
    content = models.TextField()
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Note {self.date}"


class ForageSource(models.Model):
    name = models.CharField(max_length=100)
    bloom_from = models.PositiveSmallIntegerField(null=True, blank=True, help_text='Month (1–12)')
    bloom_to = models.PositiveSmallIntegerField(null=True, blank=True, help_text='Month (1–12)')

    def __str__(self):
        return self.name


class ApiaryForage(models.Model):
    apiary = models.ForeignKey(Apiary, on_delete=models.CASCADE, related_name='forages')
    forage_source = models.ForeignKey(ForageSource, on_delete=models.CASCADE)
    active = models.BooleanField(default=True)
    notes = models.TextField(blank=True)

    class Meta:
        unique_together = ('apiary', 'forage_source')

    def __str__(self):
        return f"{self.apiary} — {self.forage_source}"


class FloraObservation(models.Model):
    apiary = models.ForeignKey(Apiary, on_delete=models.CASCADE, related_name='flora_observations')
    forage_source = models.ForeignKey(ForageSource, on_delete=models.CASCADE)
    observed_date = models.DateField()
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.apiary} — {self.forage_source} — {self.observed_date}"
