from django.contrib import admin
from django.contrib.auth.hashers import make_password
from .models import Candidate, Vote, Voter


@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'party', 'symbol')


@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ('id', 'voter_id', 'voter_name', 'candidate', 'voted_at')


@admin.register(Voter)
class VoterAdmin(admin.ModelAdmin):
    list_display = ('id', 'voter_id')

    def save_model(self, request, obj, form, change):
        if not obj.password.startswith('pbkdf2_sha256$'):
            obj.password = make_password(obj.password)

        super().save_model(request, obj, form, change)