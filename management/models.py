from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


# 1. User (Client)
class UserClient(models.Model):
	user_id = models.AutoField(primary_key=True)
	full_name = models.CharField(max_length=100)
	phone = models.CharField(max_length=15, unique=True)
	email = models.EmailField(max_length=100, unique=True)

	class Meta:
		db_table = 'user'
		verbose_name = 'User (Client)'
		verbose_name_plural = 'Users (Clients)'

	def __str__(self):
		return self.full_name


# 2. Labour
class Labour(models.Model):
	labour_id = models.IntegerField(primary_key=True)
	labour_name = models.CharField(max_length=100)
	phone = models.CharField(max_length=15, unique=True)
	experience_years = models.PositiveIntegerField()

	class Meta:
		db_table = 'labour'
		verbose_name = 'Labour'
		verbose_name_plural = 'Labourers'

	def __str__(self):
		return f"{self.labour_name} (ID: {self.labour_id})"


# 3. Skill
class Skill(models.Model):
	skill_id = models.AutoField(primary_key=True)
	skill_name = models.CharField(max_length=50, unique=True)

	class Meta:
		db_table = 'skill'
		verbose_name = 'Skill'
		verbose_name_plural = 'Skills'

	def __str__(self):
		return self.skill_name


# 4. Labour_Skill (Many-to-Many Bridge)
class LabourSkill(models.Model):
	labour = models.ForeignKey(Labour, on_delete=models.CASCADE, related_name='skills_assigned')
	skill = models.ForeignKey(Skill, on_delete=models.CASCADE, related_name='labourers_assigned')

	class Meta:
		db_table = 'labour_skill'
		unique_together = ('labour', 'skill')
		verbose_name = 'Labour Skill Mapping'
		verbose_name_plural = 'Labour Skill Mappings'

	def __str__(self):
		return f"{self.labour.labour_name} -> {self.skill.skill_name}"


# 5. Job_Request
class JobRequest(models.Model):
	job_id = models.IntegerField(primary_key=True)
	user = models.ForeignKey(UserClient, on_delete=models.SET_NULL, null=True, related_name='job_requests')
	job_title = models.CharField(max_length=100)
	required_skill = models.CharField(max_length=50)
	location = models.CharField(max_length=100)

	class Meta:
		db_table = 'job_request'
		verbose_name = 'Job Request'
		verbose_name_plural = 'Job Requests'

	def __str__(self):
		return f"{self.job_title} (ID: {self.job_id})"


# 6. Bid
class Bid(models.Model):
	bid_id = models.AutoField(primary_key=True)
	job = models.ForeignKey(JobRequest, on_delete=models.CASCADE, related_name='bids')
	labour = models.ForeignKey(Labour, on_delete=models.CASCADE, related_name='bids')
	proposed_wage = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0.01)])

	class Meta:
		db_table = 'bid'
		verbose_name = 'Bid'
		verbose_name_plural = 'Bids'

	def __str__(self):
		return f"Bid {self.bid_id}: {self.labour.labour_name} on {self.job.job_title}"


# 7. Labour_Hiring
class LabourHiring(models.Model):
	hiring_id = models.AutoField(primary_key=True)
	job = models.ForeignKey(JobRequest, on_delete=models.CASCADE, related_name='hirings')
	labour = models.ForeignKey(Labour, on_delete=models.CASCADE, related_name='hirings')
	hire_date = models.DateField()

	class Meta:
		db_table = 'labour_hiring'
		verbose_name = 'Labour Hiring Record'
		verbose_name_plural = 'Labour Hiring Records'

	def __str__(self):
		return f"Hiring {self.hiring_id}: {self.labour.labour_name}"


# 8. Contract
class Contract(models.Model):
	contract_id = models.AutoField(primary_key=True)
	job = models.ForeignKey(JobRequest, on_delete=models.CASCADE, related_name='contracts')
	labour = models.ForeignKey(Labour, on_delete=models.CASCADE, related_name='contracts')
	agreed_wage = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0.01)])

	class Meta:
		db_table = 'contract'
		verbose_name = 'Contract'
		verbose_name_plural = 'Contracts'

	def __str__(self):
		return f"Contract {self.contract_id}: Wage {self.agreed_wage}"


# 9. Attendance
class Attendance(models.Model):
	STATUS_CHOICES = [
		('Present', 'Present'),
		('Absent', 'Absent'),
		('Leave', 'Leave'),
	]
	attendance_id = models.AutoField(primary_key=True)
	labour = models.ForeignKey(Labour, on_delete=models.CASCADE, related_name='attendance_records')
	date = models.DateField()
	status = models.CharField(max_length=10, choices=STATUS_CHOICES)

	class Meta:
		db_table = 'attendance'
		verbose_name = 'Attendance Entry'
		verbose_name_plural = 'Attendance Entries'

	def __str__(self):
		return f"{self.labour.labour_name} - {self.date}: {self.status}"


# 10. Payment
class Payment(models.Model):
	payment_id = models.AutoField(primary_key=True)
	user = models.ForeignKey(UserClient, on_delete=models.SET_NULL, null=True, related_name='payments_made')
	job = models.ForeignKey(JobRequest, on_delete=models.SET_NULL, null=True, related_name='payments_received')
	amount = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0.01)])
	payment_date = models.DateTimeField(auto_now_add=True)

	class Meta:
		db_table = 'payment'
		verbose_name = 'Payment Transacted'
		verbose_name_plural = 'Payments Transacted'

	def __str__(self):
		return f"Payment {self.payment_id}: Amount {self.amount}"


# 11. Review_Rating
class ReviewRating(models.Model):
	review_id = models.AutoField(primary_key=True)
	user = models.ForeignKey(UserClient, on_delete=models.SET_NULL, null=True, related_name='reviews_written')
	labour = models.ForeignKey(Labour, on_delete=models.CASCADE, related_name='reviews_received')
	rating = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])

	class Meta:
		db_table = 'review_rating'
		verbose_name = 'Review & Rating'
		verbose_name_plural = 'Reviews & Ratings'

	def __str__(self):
		return f"Review {self.review_id}: Score {self.rating}/5"


# 12. Certification
class Certification(models.Model):
	certificate_id = models.AutoField(primary_key=True)
	labour = models.ForeignKey(Labour, on_delete=models.CASCADE, related_name='certifications')
	certificate_name = models.CharField(max_length=100)

	class Meta:
		db_table = 'certification'
		verbose_name = 'Certification'
		verbose_name_plural = 'Certifications'

	def __str__(self):
		return f"{self.certificate_name} - {self.labour.labour_name}"
