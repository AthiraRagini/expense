from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return render(request, 'index.html')

from django.shortcuts import render, redirect
from django.contrib import messages
from .models import CustomUser

def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        # Validation
        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect("register")

        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
            return redirect("register")

        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return redirect("register")

        user = CustomUser(username=username, email=email)
        user.set_password(password)
        user.save()

        messages.success(request, "Registration Successful! Login now.")
        return redirect("login")

    return render(request, "register.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            user = CustomUser.objects.get(username=username)
        except CustomUser.DoesNotExist:
            messages.error(request, "Invalid username or password")
            return redirect("login")

        if user.check_password(password):
            request.session["user_id"] = user.id
            request.session["username"] = user.username
            return redirect("dashboard")
        else:
            messages.error(request, "Invalid username or password")
            return redirect("login")

    return render(request, "login.html")


def logout_view(request):
    request.session.flush()
    return redirect("login")


# def dashboard(request):
#     if "user_id" not in request.session:
#         return redirect("login")

#     return render(request, "dashboard.html", {
#         "username": request.session.get("username")
#     })

from django.shortcuts import render
from django.db.models import Sum
from datetime import date
from .models import Income, Expense, Budget

def dashboard(request):
    # Read username from session (NOT from request.user)
    username = request.session.get("username", "User")

    today = date.today()
    current_month = today.month
    current_year = today.year

    # Total income for current month
    total_income = Income.objects.filter(
        date__month=current_month, 
        date__year=current_year
    ).aggregate(total=Sum('amount'))['total'] or 0

    # Total expenses for current month
    total_expense = Expense.objects.filter(
        date__month=current_month, 
        date__year=current_year
    ).aggregate(total=Sum('amount'))['total'] or 0

    # Current balance
    balance = total_income - total_expense

    # Budget progress
    budgets = Budget.objects.filter(month=current_month, year=current_year)
    budget_data = []
    for b in budgets:
        spent = Expense.objects.filter(
            category=b.category,
            date__month=current_month,
            date__year=current_year
        ).aggregate(total=Sum('amount'))['total'] or 0

        percent_used = int((spent / b.amount) * 100) if b.amount > 0 else 0

        budget_data.append({
            'category': b.category.title(),
            'spent': spent,
            'budget_amount': b.amount,
            'percent_used': percent_used,
            'over_budget': spent > b.amount
        })

    # Recent transactions
    recent_transactions = Expense.objects.filter(
        date__month=current_month,
        date__year=current_year
    ).order_by('-date')[:5]

    context = {
        'username': username,   # <-- Correct one
        'current_month': today.strftime('%B'),
        'total_income': total_income,
        'total_expense': total_expense,
        'balance': balance,
        'budget_data': budget_data,
        'recent_transactions': recent_transactions
    }
    return render(request, 'dashboard.html', context)

from django.shortcuts import render, redirect
from django.contrib import messages
from datetime import datetime
from django.db.models import Sum
from .models import Income, CustomUser


def add_income(request):
    if "user_id" not in request.session:
        return redirect("login")

    if request.method == "POST":
        amount = request.POST.get("amount")
        date = request.POST.get("date")
        category = request.POST.get("category")
        note = request.POST.get("note")

        user = CustomUser.objects.get(id=request.session["user_id"])

        Income.objects.create(
            user=user,
            amount=amount,
            date=date,
            category=category,
            note=note
        )

        messages.success(request, "Income added successfully!")
        return redirect("view_income")

    return render(request, "add_income.html")


def view_income(request):
    if "user_id" not in request.session:
        return redirect("login")

    user = CustomUser.objects.get(id=request.session["user_id"])
    income_list = Income.objects.filter(user=user).order_by("-date")

    return render(request, "view_income.html", {
        "income_list": income_list
    })


def monthly_income_summary(request):
    if "user_id" not in request.session:
        return redirect("login")

    user = CustomUser.objects.get(id=request.session["user_id"])
    current_month = datetime.now().month
    current_year = datetime.now().year

    total_income = Income.objects.filter(
        user=user,
        date__month=current_month,
        date__year=current_year
    ).aggregate(total=Sum("amount"))["total"] or 0

    return render(request, "income_summary.html", {
        "total_income": total_income,
        "month": current_month
    })


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Sum
from datetime import datetime
from .models import Expense, CustomUser


# Add Expense
def add_expense(request):
    if "user_id" not in request.session:
        return redirect("login")

    if request.method == "POST":
        amount = request.POST.get("amount")
        date = request.POST.get("date")
        category = request.POST.get("category")
        note = request.POST.get("note")

        user = CustomUser.objects.get(id=request.session["user_id"])

        Expense.objects.create(
            user=user,
            amount=amount,
            date=date,
            category=category,
            note=note
        )

        messages.success(request, "Expense added successfully!")
        return redirect("view_expense")

    return render(request, "add_expense.html")


# View Expense Table
def view_expense(request):
    if "user_id" not in request.session:
        return redirect("login")

    user = CustomUser.objects.get(id=request.session["user_id"])
    expenses = Expense.objects.filter(user=user).order_by("-date")

    return render(request, "view_expense.html", {"expenses": expenses})


# Edit Expense
def edit_expense(request, id):
    if "user_id" not in request.session:
        return redirect("login")

    expense = get_object_or_404(Expense, id=id)

    if request.method == "POST":
        expense.amount = request.POST.get("amount")
        expense.date = request.POST.get("date")
        expense.category = request.POST.get("category")
        expense.note = request.POST.get("note")
        expense.save()

        messages.success(request, "Expense updated successfully!")
        return redirect("view_expense")

    return render(request, "edit_expense.html", {"expense": expense})


# Delete Expense
def delete_expense(request, id):
    if "user_id" not in request.session:
        return redirect("login")

    expense = get_object_or_404(Expense, id=id)
    expense.delete()

    messages.success(request, "Expense deleted successfully!")
    return redirect("view_expense")


# Monthly Expense Summary
def monthly_expense_summary(request):
    if "user_id" not in request.session:
        return redirect("login")

    user = CustomUser.objects.get(id=request.session["user_id"])

    current_month = datetime.now().month
    current_year = datetime.now().year

    total_expense = Expense.objects.filter(
        user=user,
        date__month=current_month,
        date__year=current_year
    ).aggregate(total=Sum("amount"))["total"] or 0

    return render(request, "expense_summary.html", {
        "total_expense": total_expense,
        "month": current_month
    })

from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Budget
from .models import Expense  # Assuming you have Expense model

# SET / UPDATE BUDGET
def set_budget(request):
    if request.method == 'POST':
        category = request.POST.get('category')
        amount = request.POST.get('amount')
        month_year = request.POST.get('month')  # format: YYYY-MM

        if not category or not amount or not month_year:
            messages.error(request, "All fields are required!")
            return redirect('set_budget')

        year, month = map(int, month_year.split('-'))
        amount = float(amount)

        # Check if budget exists for same category/month/year
        budget, created = Budget.objects.update_or_create(
            category=category,
            month=month,
            year=year,
            defaults={'amount': amount}
        )

        messages.success(request, f"Budget for {category} set successfully!")
        return redirect('view_budget')

    return render(request, 'set_budget.html')


# VIEW BUDGETS WITH PROGRESS
def view_budget(request):
    import calendar
    from django.db.models import Sum

    # Get current month/year
    import datetime
    today = datetime.date.today()
    current_month = today.month
    current_year = today.year

    # Fetch budgets for current month/year
    budgets = Budget.objects.filter(month=current_month, year=current_year)

    budget_data = []
    for b in budgets:
        # Total expenses for this category
        total_expense = Expense.objects.filter(
            category=b.category,
            date__month=current_month,
            date__year=current_year
        ).aggregate(total=Sum('amount'))['total'] or 0

        percent_used = int((total_expense / b.amount) * 100) if b.amount > 0 else 0
        over_budget = total_expense > b.amount

        budget_data.append({
            'category': b.category.title(),
            'budget_amount': b.amount,
            'spent': total_expense,
            'percent_used': percent_used,
            'over_budget': over_budget
        })

    context = {
        'budget_data': budget_data,
        'month_name': calendar.month_name[current_month],
        'year': current_year
    }
    return render(request, 'view_budget.html', context)

from django.shortcuts import render
from django.db.models import Sum
from datetime import date
from .models import Income, Expense

def reports(request):
    today = date.today()
    current_year = today.year

    # -----------------------
    # 1️⃣ Expense by Category Pie Chart
    # -----------------------
    category_expenses = Expense.objects.filter(
        date__year=current_year
    ).values('category').annotate(total=Sum('amount'))

    categories = [item['category'].title() for item in category_expenses]
    expense_values = [float(item['total']) for item in category_expenses]

    # -----------------------
    # 2️⃣ Monthly Income & Expense Bar Chart
    # -----------------------
    monthly_income = []
    monthly_expense = []
    months = []

    for m in range(1, 13):
        months.append(date(2024, m, 1).strftime("%b"))

        income = Income.objects.filter(date__month=m, date__year=current_year)\
                               .aggregate(total=Sum('amount'))['total'] or 0
        expense = Expense.objects.filter(date__month=m, date__year=current_year)\
                                 .aggregate(total=Sum('amount'))['total'] or 0

        monthly_income.append(float(income))
        monthly_expense.append(float(expense))

    context = {
        "categories": categories,
        "expense_values": expense_values,
        "months": months,
        "monthly_income": monthly_income,
        "monthly_expense": monthly_expense,
    }

    return render(request, "reports.html", context)




from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Profile


# def profile(request):
#     profile, created = Profile.objects.get_or_create(user=request.user)

#     if request.method == "POST":
#         profile.phone = request.POST.get("phone")
#         profile.location = request.POST.get("location")

#         if "profile_image" in request.FILES:
#             profile.profile_image = request.FILES["profile_image"]

#         profile.save()
#         return redirect("profile")

#     return render(request, "profile.html", {"profile": profile})
# from django.shortcuts import render
# from .models import CustomUser, Profile

# def profile(request):
#     user = None
#     profile = None

#     user_id = request.session.get("customuser_id")

#     if user_id:
#         try:
#             user = CustomUser.objects.get(id=user_id)
#             profile, _ = Profile.objects.get_or_create(user=user)
#         except CustomUser.DoesNotExist:
#             # Invalid session → clean silently
#             request.session.flush()

#     if request.method == "POST" and profile:
#         profile.phone = request.POST.get("phone")
#         profile.location = request.POST.get("location")

#         if "profile_image" in request.FILES:
#             profile.profile_image = request.FILES["profile_image"]

#         profile.save()

#     return render(request, "profile.html", {
#         "profile": profile,
#         "user": user
#     })






def change_password(request):
    user = require_login(request)
    if not user:
        return redirect("login")

    msg = ""

    if request.method == "POST":
        old = request.POST["old_password"]
        new = request.POST["new_password"]

        if user.check_password(old):
            user.set_password(new)
            user.save()
            msg = "Password updated successfully!"
        else:
            msg = "Incorrect current password."

    return render(request, "change_password.html", {"msg": msg})

from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import AnonymousUser
from .models import Profile


from django.shortcuts import render, redirect
from .models import CustomUser, Profile

# -------------------------
# Profile view
# -------------------------
# def profile(request):
#     user_id = request.session.get("id")  # <-- matches login


#     user = CustomUser.objects.get(id=user_id)
#     profile, _ = Profile.objects.get_or_create(user=user)

#     return render(request, "profile.html", {
#         "user": user,
#         "profile": profile
#     })
def profile(request):
    user_id = request.session.get("user_id")

    # if not user_id:
    #     return redirect("login")

    try:
        user = CustomUser.objects.get(id=user_id)
    except CustomUser.DoesNotExist:
        request.session.flush()
        return redirect("login")

    profile, created = Profile.objects.get_or_create(user=user)

    return render(request, "profile.html", {
        "user": user,
        "profile": profile
    })

# -------------------------
# Edit Profile view
# -------------------------
# def edit_profile(request):
#     user_id = request.session.get("customuser_id")

#     # if not user_id:
#     #     return redirect("login")

#     try:
#         user = CustomUser.objects.get(id=user_id)
#     except CustomUser.DoesNotExist:
#         request.session.flush()
#         return redirect("login")

#     profile, _ = Profile.objects.get_or_create(user=user)

#     if request.method == "POST":
#         profile.phone = request.POST.get("phone", "")
#         profile.location = request.POST.get("location", "")

#         if request.FILES.get("image"):
#             profile.image = request.FILES["image"]

#         profile.save()
#         return redirect("profile")

#     return render(request, "edit_profile.html", {"profile": profile})

def edit_profile(request):
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    try:
        user = CustomUser.objects.get(id=user_id)
    except CustomUser.DoesNotExist:
        request.session.flush()
        return redirect("login")

    profile, created = Profile.objects.get_or_create(user=user)

    if request.method == "POST":
        profile.phone = request.POST.get("phone", profile.phone)
        profile.location = request.POST.get("location", profile.location)

        if request.FILES.get("image"):
            profile.image = request.FILES["image"]

        profile.save()
        return redirect("profile")

    return render(request, "edit_profile.html", {
        "user": user,
        "profile": profile
    })
