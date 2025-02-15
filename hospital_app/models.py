from registrar.models import Patient
from django.db import models
from django.conf import settings

class Visit(models.Model):
    URGENCY_CHOICES = [('urgent', 'Urgent'), ('non_urgent', 'Non-Urgent')]
    
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='visits')
    visit_date = models.DateTimeField(auto_now_add=True)
    chief_complaint = models.TextField(blank=True)  # C/C
    urgency = models.CharField(max_length=20, choices=URGENCY_CHOICES, default='non_urgent')
    history_of_present_illness = models.TextField(blank=True)  # HPI
    physical_examination = models.TextField(blank=True)  # P/E
    investigations = models.TextField(blank=True)  # Ix
    management_plan = models.TextField(blank=True)  # Mx
    clinical_diagnosis = models.TextField(blank=True)  # Clinical Dx
    treatment_plan = models.TextField(blank=True)  # Treatment Dx
    advice = models.TextField(blank=True)
    next_appointment_date = models.DateField(blank=True, null=True)
    attending_physician = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, limit_choices_to={'role': 'doctor'})
    physician_signature = models.CharField(max_length=100, blank=True)
    is_active = models.BooleanField(default=True)  # Mark visit as active by default
    status = models.CharField(
        max_length=20,
        choices=[
            ('pending_payment', 'Pending Payment'),
            ('triage', 'Triage'),
            ('ward_transfer', 'Transferred to Ward'),
            ('completed', 'Completed'),
        ],
        default='pending_payment'
    )
    assigned_ward = models.CharField(
        max_length=20,
        choices=[
            ('ipd', 'In Patient Department'),
            ('opd', 'Out Patient Department'),
            ('er', 'Emergency')
        ],
        default='opd'
        )
    @classmethod
    def get_active_visit(cls, patient):
        """Get the active visit for a patient."""
        return cls.objects.filter(patient=patient, is_active=True).first()
    def __str__(self):
        return f"Visit on {self.visit_date} by {self.patient}"


class TriageRecord(models.Model):
    STATUS_CHOICE = (('pending', 'Pending'), ('completed', 'Completed'))

    visit = models.OneToOneField(Visit, on_delete=models.CASCADE, related_name='triage_record')
    blood_pressure = models.CharField(max_length=20, blank=True)  # BP
    pulse_rate = models.PositiveIntegerField(blank=True, null=True)  # PR
    respiratory_rate = models.PositiveIntegerField(blank=True, null=True)  # RR
    temperature = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)  # T0
    weight = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)  # Wt
    height = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)  # Ht
    bmi = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)  # BMI
    oxygen_saturation = models.DecimalField(max_digits=4, decimal_places=1, blank=True, null=True)  # pO2
    status = models.CharField(max_length=20, choices=STATUS_CHOICE, default='pending')
    recorded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, limit_choices_to={'role': 'nurse'})
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Vitals for {self.visit}"


class SystemExamination(models.Model):
    visit = models.OneToOneField(Visit, on_delete=models.CASCADE, related_name='system_examination')
    heent = models.TextField(blank=True)  # HEENT
    lungs = models.TextField(blank=True)  # LGS
    cardiovascular = models.TextField(blank=True)  # CVS
    gastrointestinal = models.TextField(blank=True)  # GIS
    genitourinary = models.TextField(blank=True)  # GUS
    musculoskeletal = models.TextField(blank=True)  # MSS
    neurological = models.TextField(blank=True)  # NS

    def __str__(self):
        return f"System Exam for {self.visit}"
    

from django.db import models

class LabRequest(models.Model):
    # Patient Information
    visit = models.OneToOneField(Visit, on_delete=models.CASCADE, related_name='lab_examination')
    request_date = models.DateField(auto_now_add=True)

    # Parasitology
    stool_exam_direct_wet_smear = models.CharField(max_length=100, blank=True)
    occult_strip_test = models.CharField(max_length=100, blank=True)
    blood_film = models.CharField(max_length=100, blank=True)

    # Urinalysis
    urinalysis_microscopic = models.CharField(max_length=100, blank=True)
    urinalysis_chemical_test = models.CharField(max_length=100, blank=True)
    urinalysis_wbc_hpf = models.CharField(max_length=100, blank=True)
    urinalysis_color = models.CharField(max_length=100, blank=True)
    urinalysis_rbc_hpf = models.CharField(max_length=100, blank=True)
    urinalysis_ph = models.CharField(max_length=100, blank=True)
    urinalysis_ept_cell = models.CharField(max_length=100, blank=True)
    urinalysis_sggr = models.CharField(max_length=100, blank=True)
    urinalysis_bacteria = models.CharField(max_length=100, blank=True)
    urinalysis_protein = models.CharField(max_length=100, blank=True)
    urinalysis_cost = models.CharField(max_length=100, blank=True)
    urinalysis_k_b = models.CharField(max_length=100, blank=True)
    urinalysis_sugar = models.CharField(max_length=100, blank=True)
    urinalysis_bill = models.CharField(max_length=100, blank=True)
    urinalysis_urob = models.CharField(max_length=100, blank=True)
    urinalysis_blood_in_urine = models.CharField(max_length=100, blank=True)
    urinalysis_leukocyte = models.CharField(max_length=100, blank=True)
    urinalysis_nitrite = models.CharField(max_length=100, blank=True)

    # Hematology
    hematology_hgb = models.CharField(max_length=100, blank=True)
    hematology_hct = models.CharField(max_length=100, blank=True)
    hematology_wbr = models.CharField(max_length=100, blank=True)
    hematology_esr = models.CharField(max_length=100, blank=True)
    hematology_diff_count_n = models.CharField(max_length=100, blank=True)
    hematology_diff_count_l = models.CharField(max_length=100, blank=True)
    hematology_diff_count_m = models.CharField(max_length=100, blank=True)
    hematology_diff_count_e = models.CharField(max_length=100, blank=True)
    hematology_diff_count_b = models.CharField(max_length=100, blank=True)

    # Bacteriology
    bacteriology_gram_stain = models.CharField(max_length=100, blank=True)
    bacteriology_west_smear = models.CharField(max_length=100, blank=True)
    bacteriology_afb = models.CharField(max_length=100, blank=True)

    # Serology
    serology_widal_test = models.CharField(max_length=100, blank=True)
    serology_well_felix = models.CharField(max_length=100, blank=True)
    serology_hipylori = models.CharField(max_length=100, blank=True)
    serology_hbsap = models.CharField(max_length=100, blank=True)
    serology_rpr = models.CharField(max_length=100, blank=True)
    serology_fbs = models.CharField(max_length=100, blank=True)
    serology_rbs = models.CharField(max_length=100, blank=True)
    serology_blood_group = models.CharField(max_length=100, blank=True)
    serology_rh_factor = models.CharField(max_length=100, blank=True)

    # Pregnancy Test
    pregnancy_test = models.CharField(max_length=100, blank=True)

    # Signatures
    ordering_nurse_signature = models.CharField(max_length=100)
    lab_technician_signature = models.CharField(max_length=100)

    def __str__(self):
        return f"Lab Request for {self.patient_name} on {self.request_date}"




class Prescription(models.Model):
    # Patient Information
    visit = models.OneToOneField(Visit, on_delete=models.CASCADE, related_name='prescription')

    # Diagnosis and Treatment
    treatment_given = models.TextField(blank=True)  # Drug name, strength, dosage, duration

    price_of_each_item = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    # Dispenser Information
    dispenser = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, limit_choices_to={'role': 'pharmacist'}, related_name='dispenser')

    # Prescriber Information
    prescriber = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, limit_choices_to={'role': 'doctor'}, related_name='prescriber')
   

    # Date
    prescription_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Prescription for {self.visit.patient} on {self.prescription_date}"