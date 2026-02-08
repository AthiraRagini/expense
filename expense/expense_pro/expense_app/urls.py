from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path("register/", views.register, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),

    path("add-income/", views.add_income, name="add_income"),
    path("view-income/", views.view_income, name="view_income"),
    path("income-summary/", views.monthly_income_summary, name="income_summary"),

    path("add-expense/", views.add_expense, name="add_expense"),
    path("view-expense/", views.view_expense, name="view_expense"),
    path("edit-expense/<int:id>/", views.edit_expense, name="edit_expense"),
    path("delete-expense/<int:id>/", views.delete_expense, name="delete_expense"),
    path("expense-summary/", views.monthly_expense_summary, name="expense_summary"),

    path('budget/set/', views.set_budget, name='set_budget'),
    path('budget/view/', views.view_budget, name='view_budget'),

    path('reports/', views.reports, name='reports'),

    path("profile/", views.profile, name="profile"),
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path("profile/change-password/", views.change_password, name="change_password"),
]