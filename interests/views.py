from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from profiles.models import Profile
from .models import Interest


@login_required
def send_interest(request, pk):
    me = Profile.objects.filter(user=request.user, is_approved=True).first()
    other = get_object_or_404(Profile, pk=pk, is_approved=True)
    if request.method == 'POST' and me and me != other:
        Interest.objects.get_or_create(sender=me, receiver=other)
        messages.success(request, 'Interest bhej diya gaya.')
    return redirect('profile_detail', pk=pk)


@login_required
def inbox(request):
    me = Profile.objects.filter(user=request.user).first()
    if not me:
        return redirect('create_profile')
    received = Interest.objects.filter(receiver=me).select_related('sender')
    sent = Interest.objects.filter(sender=me).select_related('receiver')
    return render(request, 'interests/inbox.html', {'received': received, 'sent': sent})


@login_required
def respond(request, pk, action):
    me = Profile.objects.filter(user=request.user).first()
    interest = get_object_or_404(Interest, pk=pk, receiver=me)
    if request.method == 'POST' and action in ('accepted', 'rejected'):
        interest.status = action
        interest.save()
    return redirect('inbox')