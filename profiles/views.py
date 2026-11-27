from datetime import date, timedelta
from django.shortcuts import render, redirect, get_object_or_404
from django.http import Http404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Profile
from .forms import ProfileForm
from .matching import match_score
from interests.models import Interest

def home(request):
    count = Profile.objects.filter(is_approved=True).count()
    return render(request, 'home.html', {'approved_count': count})


@login_required
def create_profile(request):
    profile = Profile.objects.filter(user=request.user).first()
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            new_profile = form.save(commit=False)
            new_profile.user = request.user
            new_profile.save()
            messages.success(request, 'Profile save ho gayi. Admin approval ka intezar karein.')
            return redirect('my_profile')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'profiles/profile_form.html', {'form': form})


@login_required
def my_profile(request):
    profile = Profile.objects.filter(user=request.user).first()
    if not profile:
        return redirect('create_profile')
    return render(request, 'profiles/my_profile.html', {'profile': profile})


@login_required
def profile_list(request):
    me = Profile.objects.filter(user=request.user).first()
    if not me:
        return redirect('create_profile')

    # sirf approved aur ulte gender ki profiles
    qs = Profile.objects.filter(is_approved=True).exclude(gender=me.gender)

    city = request.GET.get('city', '').strip()
    education = request.GET.get('education', '').strip()
    min_age = request.GET.get('min_age', '')
    max_age = request.GET.get('max_age', '')
    today = date.today()

    if city:
        qs = qs.filter(city__icontains=city)
    if education:
        qs = qs.filter(education__icontains=education)
    if min_age.isdigit():
        qs = qs.filter(date_of_birth__lte=today - timedelta(days=int(min_age) * 365.25))
    if max_age.isdigit():
        qs = qs.filter(date_of_birth__gt=today - timedelta(days=(int(max_age) + 1) * 365.25))

    results = [(p, match_score(me, p)) for p in qs]
    results.sort(key=lambda item: item[1], reverse=True)   # sab se acha match upar
    return render(request, 'profiles/profile_list.html', {'results': results})


@login_required
def profile_detail(request, pk):
    profile = get_object_or_404(Profile, pk=pk)
    me = Profile.objects.filter(user=request.user).first()
    is_owner = me is not None and me.pk == profile.pk

    if not profile.is_approved and not is_owner and not request.user.is_staff:
        raise Http404

    score = None
    already_sent = False
    if me and not is_owner:
        score = match_score(me, profile)
        already_sent = Interest.objects.filter(sender=me, receiver=profile).exists()

    context = {
        'profile': profile,
        'score': score,
        'already_sent': already_sent,
        'can_send': bool(me and me.is_approved and not is_owner),
    }
    return render(request, 'profiles/profile_detail.html', context)