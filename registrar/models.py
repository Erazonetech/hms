from django.db import models

class Address(models.Model):
    region = models.CharField(max_length=100, null=True, blank=True)
    zone = models.CharField(max_length=100, null=True, blank=True)
    woreda = models.CharField(max_length=100, null=True, blank=True)
    kebele = models.CharField(max_length=100, null=True, blank=True)
    ketena = models.CharField(max_length=100, null=True, blank=True)
    house_no = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return f"{self.region}, {self.zone}, {self.woreda}"

class Patient(models.Model):
    GENDER_CHOICES = [('M', 'Male'), ('F', 'Female')]
    record_no = models.CharField(max_length=8, unique=True, editable=False)
    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    dob = models.DateField()  # Date of Birth
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    phone = models.CharField(max_length=15, unique=True)
    address = models.ForeignKey(Address, on_delete=models.CASCADE)
    national_id = models.CharField(max_length=20, unique=True, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.middle_name} (MRN: {self.record_no})"
    
    def save(self, *args, **kwargs):
        if not self.record_no:
            self.record_no = self.generate_unique_record_no()
        super().save(*args, **kwargs)

    @classmethod
    def generate_unique_record_no(cls):
        """Generate the next available 8-digit record_no (00000000 - 99999999)"""
        last_patient = cls.objects.order_by('-record_no').first()
        if last_patient and last_patient.record_no.isdigit():
            next_number = int(last_patient.record_no) + 1
        else:
            next_number = 0  # Start from 00000000

        return f"{next_number:08d}"
