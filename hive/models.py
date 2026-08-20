import uuid

from django.conf import settings
from django.db import models


class Hive(models.Model):
    class FrameType(models.TextChoices):
        LANGSTROTH = 'langstroth', 'Langstroth'
        DADANT = 'dadant', 'Dadant'
        ZANDER = 'zander', 'Zander'
        OTHER = 'other', 'Other'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=20)
    brood_frame_type = models.CharField(max_length=20, choices=FrameType.choices)
    super_frame_type = models.CharField(max_length=20, choices=FrameType.choices)
    frames_per_box = models.PositiveSmallIntegerField()
    color = models.CharField(max_length=30, blank=True)
    is_temporary = models.BooleanField(default=False)
    inspection_interval_days = models.PositiveSmallIntegerField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class HiveLocation(models.Model):
    hive = models.ForeignKey(Hive, on_delete=models.CASCADE, related_name='locations')
    apiary = models.ForeignKey('apiary.Apiary', on_delete=models.CASCADE, related_name='hive_locations')
    date_from = models.DateField()
    date_to = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.hive} @ {self.apiary} from {self.date_from}"


class HiveEvent(models.Model):
    class EventType(models.TextChoices):
        COLONY_STARTED = 'colony_started', 'Colony started'
        COLONY_DIED = 'colony_died', 'Colony died'
        COLONY_MOVED = 'colony_moved', 'Colony moved'
        MERGED_IN = 'merged_in', 'Merged in'
        MERGED_OUT = 'merged_out', 'Merged out'
        SPLIT_FROM = 'split_from', 'Split from'
        SWARM_LEFT = 'swarm_left', 'Swarm left'
        WINTER_PREP = 'winter_prep', 'Winter preparation'
        SPRING_OPENING = 'spring_opening', 'Spring opening'

    hive = models.ForeignKey(Hive, on_delete=models.CASCADE, related_name='events')
    date = models.DateField()
    event_type = models.CharField(max_length=20, choices=EventType.choices)
    related_hive = models.ForeignKey(
        Hive,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='related_events',
    )
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.hive} — {self.get_event_type_display()} — {self.date}"


class HiveWeight(models.Model):
    hive = models.ForeignKey(Hive, on_delete=models.CASCADE, related_name='weights')
    date = models.DateField()
    weight_kg = models.DecimalField(max_digits=6, decimal_places=2)
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.hive} — {self.weight_kg} kg — {self.date}"


class QueenRearing(models.Model):
    source_hive = models.ForeignKey(Hive, on_delete=models.SET_NULL, null=True, blank=True, related_name='queens_sourced')
    cell_builder_hive = models.ForeignKey(Hive, on_delete=models.SET_NULL, null=True, blank=True, related_name='queens_built')
    graft_date = models.DateField()
    cells_grafted = models.PositiveSmallIntegerField(null=True, blank=True)
    cells_successful = models.PositiveSmallIntegerField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Queen rearing {self.graft_date} (source: {self.source_hive})"


class Queen(models.Model):
    class Breed(models.TextChoices):
        CARNIOLAN = 'carniolan', 'Carniolan'
        ITALIAN = 'italian', 'Italian'
        BUCKFAST = 'buckfast', 'Buckfast'
        LOCAL = 'local', 'Local'
        UNKNOWN = 'unknown', 'Unknown'

    class Status(models.TextChoices):
        ACTIVE = 'active', 'Active'
        REPLACED = 'replaced', 'Replaced'
        DEAD = 'dead', 'Dead'
        LOST = 'lost', 'Lost'
        UNKNOWN = 'unknown', 'Unknown'

    class EndedReason(models.TextChoices):
        REPLACED = 'replaced', 'Replaced by beekeeper'
        SUPERSEDED = 'superseded', 'Superseded by bees'
        DEAD = 'dead', 'Found dead'
        LOST = 'lost', 'Lost'
        MERGED = 'merged', 'Colony merged (fate unknown)'
        UNKNOWN = 'unknown', 'Unknown'

    class Aggressiveness(models.TextChoices):
        CALM = 'calm', 'Calm'
        MILD = 'mild', 'Mild'
        MODERATE = 'moderate', 'Moderate'
        AGGRESSIVE = 'aggressive', 'Aggressive'
        VERY_AGGRESSIVE = 'very_aggressive', 'Very aggressive'

    hive = models.ForeignKey(Hive, on_delete=models.CASCADE, related_name='queens')
    rearing = models.ForeignKey(QueenRearing, on_delete=models.SET_NULL, null=True, blank=True, related_name='queens')
    introduced_date = models.DateField(null=True, blank=True)
    birth_year = models.PositiveSmallIntegerField(null=True, blank=True)
    breed = models.CharField(max_length=20, choices=Breed.choices, blank=True)
    marked = models.BooleanField(default=False)
    mark_color = models.CharField(max_length=30, blank=True)
    aggressiveness = models.CharField(max_length=20, choices=Aggressiveness.choices, blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.ACTIVE)
    ended_date = models.DateField(null=True, blank=True)
    ended_reason = models.CharField(max_length=20, choices=EndedReason.choices, blank=True)
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Queen @ {self.hive} (introduced {self.introduced_date or self.birth_year or '?'})"
