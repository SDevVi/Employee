from django.shortcuts import render, redirect
from django.views import View
from employees.models import Employee
from employees.forms import EmployeeForm

class AddEmployee(View):
    def get(self, request):
        form_instance = EmployeeForm()
        context = {'form': form_instance}
        return render(request, 'add_employee.html', context)

    def post(self, request):
        form_instance = EmployeeForm(request.POST, request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('employees:employee_list')

        context = {'form': form_instance}
        return render(request, 'add_employee.html', context)


class Employeelist(View):
    def get(self, request):
        employees = Employee.objects.all()
        context = {'employees': employees}
        return render(request, 'employee_list.html', context)


