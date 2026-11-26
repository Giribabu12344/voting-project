from django.shortcuts import render, redirect
from .models import Candidate, Vote, Voter
from django.db.models import Count
from django.contrib.auth.hashers import check_password


def home(request):
    return render(request, 'voting/home.html')


def register(request):
    candidates = Candidate.objects.all()

    # Check whether voter is logged in
    if 'voter_id' not in request.session:
        return redirect('voter_login')

    if request.method == 'POST':

        voter_id = request.session['voter_id']
        voter_name = request.POST.get('name')
        candidate_id = request.POST.get('candidate')

        # Check if Voter ID has already voted
        if Vote.objects.filter(voter_id=voter_id).exists():
            return render(request, 'voting/register.html', {
                'candidates': candidates,
                'error': 'This Voter ID has already voted.'
            })

        # Get selected candidate
        try:
            candidate = Candidate.objects.get(id=candidate_id)
        except Candidate.DoesNotExist:
            return render(request, 'voting/register.html', {
                'candidates': candidates,
                'error': 'Please select a valid candidate.'
            })

        # Save the vote
        Vote.objects.create(
            voter_id=voter_id,
            voter_name=voter_name,
            candidate=candidate
        )

        # Show confirmation page
        return render(request, 'voting/confirmation.html', {
            'voter_id': voter_id,
            'voter_name': voter_name,
            'candidate': candidate
        })

    # GET request
    return render(request, 'voting/register.html', {
        'candidates': candidates
    })


def results(request):
    candidates = Candidate.objects.annotate(
        vote_count=Count('vote')
    ).order_by('-vote_count')

    total_votes = Vote.objects.count()

    return render(request, 'voting/results.html', {
        'candidates': candidates,
        'total_votes': total_votes
    })


def voter_login(request):

    if request.method == 'POST':

        voter_id = request.POST.get('voter_id')
        password = request.POST.get('password')

        try:
            voter = Voter.objects.get(voter_id=voter_id)

            # Check the secure hashed password
            if check_password(password, voter.password):

                # Store Voter ID in session
                request.session['voter_id'] = voter.voter_id

                # Go to dashboard
                return redirect('dashboard')

            else:
                return render(request, 'voting/login.html', {
                    'error': 'Invalid Voter ID or Password.'
                })

        except Voter.DoesNotExist:

            return render(request, 'voting/login.html', {
                'error': 'Invalid Voter ID or Password.'
            })

    return render(request, 'voting/login.html')


def voter_logout(request):
    request.session.flush()
    return redirect('voter_login')


def dashboard(request):

    if 'voter_id' not in request.session:
        return redirect('voter_login')

    voter_id = request.session['voter_id']

    has_voted = Vote.objects.filter(
        voter_id=voter_id
    ).exists()

    return render(request, 'voting/dashboard.html', {
        'voter_id': voter_id,
        'has_voted': has_voted
    })