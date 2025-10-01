from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone


class User(AbstractUser):
    """Custom User model that matches the existing user table"""

    email = models.EmailField(unique=True)
    password_hash = models.CharField(max_length=256)
    first_name = models.CharField(max_length=256)
    last_name = models.CharField(max_length=256, default="")
    phone = models.CharField(max_length=256)
    dob = models.DateField()
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = [
        "first_name",
        "last_name",
        "phone",
        "dob",
    ]

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.email})"

    @property
    def password(self):
        return self.password_hash

    @password.setter
    def password(self, value):
        self.password_hash = value

    class Meta:
        db_table = "user"
        verbose_name = "User"
        verbose_name_plural = "Users"


class Country(models.Model):
    """Country model"""

    name = models.CharField(max_length=128, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = "country"
        verbose_name = "Country"
        verbose_name_plural = "Countries"


class City(models.Model):
    """City model"""

    name = models.CharField(max_length=128)
    country = models.ForeignKey(
        Country,
        on_delete=models.CASCADE,
        related_name="cities",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name}, {self.country.name}"

    class Meta:
        db_table = "city"
        verbose_name = "City"
        verbose_name_plural = "Cities"
        unique_together = ["name", "country"]


class Hotel(models.Model):
    """Hotel model"""

    name = models.CharField(max_length=128, unique=True)
    rating = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        null=True,
        blank=True,
    )
    url = models.URLField(max_length=255)
    city = models.ForeignKey(
        City,
        on_delete=models.CASCADE,
        related_name="hotels",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.city.name})"

    class Meta:
        db_table = "hotel"
        verbose_name = "Hotel"
        verbose_name_plural = "Hotels"


class Role(models.Model):
    """Role model"""

    name = models.CharField(max_length=128, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = "role"
        verbose_name = "Role"
        verbose_name_plural = "Roles"


class UserRole(models.Model):
    """User-Role relationship model"""

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="user_roles",
    )
    role = models.ForeignKey(
        Role,
        on_delete=models.CASCADE,
        related_name="user_roles",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.email} - {self.role.name}"

    class Meta:
        db_table = "user_role"
        verbose_name = "User Role"
        verbose_name_plural = "User Roles"
        unique_together = ["user", "role"]


class Booking(models.Model):
    """Booking model"""

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("confirmed", "Confirmed"),
        ("cancelled", "Cancelled"),
        ("completed", "Completed"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="bookings",
    )
    hotel = models.ForeignKey(
        Hotel,
        on_delete=models.CASCADE,
        related_name="bookings",
    )
    since = models.DateField()
    until = models.DateField()
    code = models.CharField(max_length=64, unique=True)
    status = models.CharField(
        max_length=64,
        choices=STATUS_CHOICES,
        default="pending",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Booking {self.code} - {self.hotel.name}"

    class Meta:
        db_table = "booking"
        verbose_name = "Booking"
        verbose_name_plural = "Bookings"


class Visit(models.Model):
    """Visit model"""

    STATUS_CHOICES = [
        ("scheduled", "Scheduled"),
        ("in_progress", "In Progress"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    ]

    booking = models.ForeignKey(
        Booking,
        on_delete=models.CASCADE,
        related_name="visits",
    )
    status = models.CharField(
        max_length=32, choices=STATUS_CHOICES
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Visit {self.id} - {self.booking.code}"

    class Meta:
        db_table = "visit"
        verbose_name = "Visit"
        verbose_name_plural = "Visits"


class Criterion(models.Model):
    """Criterion model"""

    name = models.CharField(max_length=128, unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = "criterion"
        verbose_name = "Criterion"
        verbose_name_plural = "Criteria"


class CriterionAnswer(models.Model):
    """Criterion Answer model"""

    criterion = models.ForeignKey(
        Criterion,
        on_delete=models.CASCADE,
        related_name="answers",
    )
    visit = models.ForeignKey(
        Visit,
        on_delete=models.CASCADE,
        related_name="criteria_answers",
    )
    rate = models.IntegerField()
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.criterion.name} - {self.visit.booking.code}"

    class Meta:
        db_table = "criterion_answer"
        verbose_name = "Criterion Answer"
        verbose_name_plural = "Criterion Answers"


class CriterionAnswerPhoto(models.Model):
    """Criterion Answer Photo model"""

    criterion_answer = models.ForeignKey(
        CriterionAnswer,
        on_delete=models.CASCADE,
        related_name="photos",
    )
    s3_url = models.URLField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Photo for {self.criterion_answer}"

    class Meta:
        db_table = "criterion_answer_photo"
        verbose_name = "Criterion Answer Photo"
        verbose_name_plural = "Criterion Answer Photos"


class Promocode(models.Model):
    """Promocode model"""

    code = models.CharField(max_length=128, unique=True)
    discount_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
    )
    discount_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
    )
    is_active = models.BooleanField(default=True)
    valid_from = models.DateTimeField(null=True, blank=True)
    valid_until = models.DateTimeField(
        null=True, blank=True
    )
    usage_limit = models.IntegerField(null=True, blank=True)
    used_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Promocode {self.code}"

    class Meta:
        db_table = "promocode"
        verbose_name = "Promocode"
        verbose_name_plural = "Promocodes"
