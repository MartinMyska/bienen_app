from django.conf import settings
from django.db import models


class Inspection(models.Model):
    class BroodPattern(models.TextChoices):
        GOOD = 'good', 'Good'
        SPOTTY = 'spotty', 'Spotty'
        NONE = 'none', 'None'

    class Population(models.TextChoices):
        LOW = 'low', 'Low'
        MEDIUM = 'medium', 'Medium'
        HIGH = 'high', 'High'

    class HoneyStores(models.TextChoices):
        LOW = 'low', 'Low'
        MEDIUM = 'medium', 'Medium'
        HIGH = 'high', 'High'

    class WeatherCondition(models.TextChoices):
        SUNNY = 'sunny', 'Sunny'
        CLOUDY = 'cloudy', 'Cloudy'
        RAINY = 'rainy', 'Rainy'
        WINDY = 'windy', 'Windy'

    class Aggressiveness(models.TextChoices):
        CALM = 'calm', 'Calm'
        MILD = 'mild', 'Mild'
        MODERATE = 'moderate', 'Moderate'
        AGGRESSIVE = 'aggressive', 'Aggressive'
        VERY_AGGRESSIVE = 'very_aggressive', 'Very aggressive'

    hive = models.ForeignKey('hive.Hive', on_delete=models.CASCADE, related_name='inspections')
    date = models.DateField()
    # box configuration
    brood_boxes = models.PositiveSmallIntegerField()
    honey_supers = models.PositiveSmallIntegerField(default=0)
    queen_excluder = models.BooleanField()
    # brood observations
    queen_seen = models.BooleanField(null=True, blank=True)
    eggs_seen = models.BooleanField(null=True, blank=True)
    larvae_seen = models.BooleanField(null=True, blank=True)
    capped_brood_seen = models.BooleanField(null=True, blank=True)
    queen_cells_seen = models.BooleanField(null=True, blank=True)
    queen_cells_count = models.PositiveSmallIntegerField(null=True, blank=True)
    brood_pattern = models.CharField(max_length=10, choices=BroodPattern.choices, blank=True)
    # colony state
    population = models.CharField(max_length=10, choices=Population.choices, blank=True)
    honey_stores = models.CharField(max_length=10, choices=HoneyStores.choices, blank=True)
    aggressiveness = models.CharField(max_length=20, choices=Aggressiveness.choices, blank=True)
    # conditions
    temperature = models.SmallIntegerField(null=True, blank=True, help_text='°C')
    weather_condition = models.CharField(max_length=10, choices=WeatherCondition.choices, blank=True)
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.hive} inspection {self.date}"


class VarroaCount(models.Model):
    class Method(models.TextChoices):
        ALCOHOL_WASH = 'alcohol_wash', 'Alcohol wash'
        STICKY_BOARD = 'sticky_board', 'Sticky board'
        SUGAR_ROLL = 'sugar_roll', 'Sugar roll'

    hive = models.ForeignKey('hive.Hive', on_delete=models.CASCADE, related_name='varroa_counts')
    date = models.DateField()
    method = models.CharField(max_length=20, choices=Method.choices)
    mite_count = models.PositiveSmallIntegerField()
    sample_size = models.PositiveSmallIntegerField()
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def mites_per_100_bees(self):
        if self.sample_size:
            return round(self.mite_count / self.sample_size * 100, 1)
        return None

    def __str__(self):
        return f"{self.hive} varroa {self.date} ({self.method})"


class Harvest(models.Model):
    class ProductType(models.TextChoices):
        HONEY = 'honey', 'Honey'
        WAX = 'wax', 'Wax'
        PROPOLIS = 'propolis', 'Propolis'
        POLLEN = 'pollen', 'Pollen'
        VENOM = 'venom', 'Venom'

    class Unit(models.TextChoices):
        KG = 'kg', 'kg'
        G = 'g', 'g'
        ML = 'ml', 'ml'
        MG = 'mg', 'mg'

    hive = models.ForeignKey('hive.Hive', on_delete=models.CASCADE, null=True, blank=True, related_name='harvests')
    apiary = models.ForeignKey('apiary.Apiary', on_delete=models.CASCADE, null=True, blank=True, related_name='harvests')
    date = models.DateField()
    product_type = models.CharField(max_length=10, choices=ProductType.choices)
    amount = models.DecimalField(max_digits=8, decimal_places=3)
    unit = models.CharField(max_length=2, choices=Unit.choices)
    subtype = models.CharField(max_length=100, blank=True, help_text='e.g. spring, forest, rape')
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_product_type_display()} {self.amount}{self.unit} — {self.date}"


class Treatment(models.Model):
    hive = models.ForeignKey('hive.Hive', on_delete=models.CASCADE, related_name='treatments')
    date = models.DateField()
    product = models.CharField(max_length=100)
    dosage = models.CharField(max_length=100, blank=True)
    safe_to_harvest_after = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.hive} — {self.product} — {self.date}"


class Feeding(models.Model):
    class FeedType(models.TextChoices):
        SYRUP_1_1 = 'syrup_1_1', 'Syrup 1:1'
        SYRUP_2_1 = 'syrup_2_1', 'Syrup 2:1'
        FONDANT = 'fondant', 'Fondant'
        CANDY = 'candy', 'Candy'
        OTHER = 'other', 'Other'

    hive = models.ForeignKey('hive.Hive', on_delete=models.CASCADE, related_name='feedings')
    date = models.DateField()
    amount_kg = models.DecimalField(max_digits=6, decimal_places=2)
    feed_type = models.CharField(max_length=10, choices=FeedType.choices)
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.hive} — {self.get_feed_type_display()} {self.amount_kg} kg — {self.date}"


class Task(models.Model):
    hive = models.ForeignKey('hive.Hive', on_delete=models.CASCADE, null=True, blank=True, related_name='tasks')
    apiary = models.ForeignKey('apiary.Apiary', on_delete=models.CASCADE, null=True, blank=True, related_name='tasks')
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='assigned_tasks',
    )
    due_date = models.DateField()
    description = models.TextField()
    interval_days = models.PositiveSmallIntegerField(null=True, blank=True, help_text='If set, a new task is created on completion')
    completed = models.BooleanField(default=False)
    completed_date = models.DateField(null=True, blank=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='created_tasks',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.description[:60]} — due {self.due_date}"


class Photo(models.Model):
    file = models.ImageField(upload_to='photos/%Y/%m/')
    caption = models.TextField(blank=True)
    hive = models.ForeignKey('hive.Hive', on_delete=models.CASCADE, null=True, blank=True, related_name='photos')
    inspection = models.ForeignKey(Inspection, on_delete=models.CASCADE, null=True, blank=True, related_name='photos')
    queen = models.ForeignKey('hive.Queen', on_delete=models.CASCADE, null=True, blank=True, related_name='photos')
    apiary = models.ForeignKey('apiary.Apiary', on_delete=models.CASCADE, null=True, blank=True, related_name='photos')
    uploaded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Photo {self.pk} — {self.uploaded_at.date()}"
