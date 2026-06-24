from django.contrib import admin
from .models import (
	UserClient, Labour, Skill, LabourSkill, JobRequest,
	Bid, LabourHiring, Contract, Attendance, Payment,
	ReviewRating, Certification
)


@admin.register(UserClient)
class UserClientAdmin(admin.ModelAdmin):
	list_display = ('user_id', 'full_name', 'phone', 'email')
	search_fields = ('full_name', 'phone', 'email')


@admin.register(Labour)
class LabourAdmin(admin.ModelAdmin):
	list_display = ('labour_id', 'labour_name', 'phone', 'experience_years')
	search_fields = ('labour_name', 'phone')
	list_filter = ('experience_years',)


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
	list_display = ('skill_id', 'skill_name')
	search_fields = ('skill_name',)


@admin.register(LabourSkill)
class LabourSkillAdmin(admin.ModelAdmin):
	list_display = ('labour', 'skill')
	list_filter = ('skill',)


@admin.register(JobRequest)
class JobRequestAdmin(admin.ModelAdmin):
	list_display = ('job_id', 'user', 'job_title', 'required_skill', 'location')
	search_fields = ('job_title', 'location', 'required_skill')
	list_filter = ('location', 'required_skill')


@admin.register(Bid)
class BidAdmin(admin.ModelAdmin):
	list_display = ('bid_id', 'job', 'labour', 'proposed_wage')
	list_filter = ('job', 'labour')


@admin.register(LabourHiring)
class LabourHiringAdmin(admin.ModelAdmin):
	list_display = ('hiring_id', 'job', 'labour', 'hire_date')
	list_filter = ('hire_date',)


@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
	list_display = ('contract_id', 'job', 'labour', 'agreed_wage')


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
	list_display = ('attendance_id', 'labour', 'date', 'status')
	list_filter = ('status', 'date')


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
	list_display = ('payment_id', 'user', 'job', 'amount', 'payment_date')
	list_filter = ('payment_date',)


@admin.register(ReviewRating)
class ReviewRatingAdmin(admin.ModelAdmin):
	list_display = ('review_id', 'user', 'labour', 'rating')
	list_filter = ('rating',)


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
	list_display = ('certificate_id', 'labour', 'certificate_name')
	search_fields = ('certificate_name',)
