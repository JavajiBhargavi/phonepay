from django.shortcuts import render,redirect
from django.http import HttpResponse
from.models import Users,Operators,States,Bank,Plans,Upi_Accounts,Recharge,Billers,Loans,Loan_Emi,Loan_Payment_History,Payment_History
from datetime import datetime
import math

def home(request):
    return render(request,'home.html')
    # return HttpResponse("Welcome to register page")


def login(request):
    return render(request,'login-page.html')

def registration(request):
    return render(request,'registration.html')



def otp(request):
    return render(request,'send-otp.html')

def dth_success(request):
    return render(request,'dth-successfully.html')

def emi_success(request):
    return render(request,'loan-emi-successfully.html')


def scanner(request):
    return render(request,'scanner.html')

def scanner_pin(request):
    return render(request,'scanner-pin.html')

def history(request):
    return render(request,'history.html')

def profile(request):
    return render(request,'profile-page.html')

def edit_profile(request):
    return render(request,'edit-profile.html')

def profile_settings(request):
    return render(request,'profile-settings.html')

def change_upi(request):
    return render(request,'change-upi-pin.html')

def login_success(request):
    return render(request,'login-success.html')

def notifications(request):
    return render(request,'profile-notifications.html')

def language(request):
    return render(request,'language.html')

def help_support(request):
    return render(request,'help.html')

def request_page(request):
    return render(request,'request-page.html')

def alert(request):
    return render(request,'alert-page.html')

def search_page(request):
    return render(request,'search-page.html')


def loan_submitted(request):
    return render(request,'loan-submitted.html')


def notification(request):
    return render(request,'notifications.html')

def transaction_history(request):
    return render(request,'transaction-history.html')


def upi_accounts(request):

       upi_accounts = Upi_Accounts.objects.filter(mobile="6281852234")
       return render(request, 'upi-accounts.html',{'all_upi':upi_accounts})

def upi_accounts_pin(request):
    if request.method=="POST":
        upi_id = request.POST.get('upi_id')
        pin = request.POST.get('pin')
        upi_accounts = Upi_Accounts.objects.filter(upi_id=upi_id).first()
        upi_amount = upi_accounts.amount
        upi_pin=upi_accounts.pin
        print(upi_pin)
        print(upi_amount)
        return render(request, 'upi-accounts-pin.html',{'upi_id':upi_id,'upi_amount':upi_amount,'upi_pin':upi_pin,'pin':pin})

def upi_accounts_pin_no(request):
    if request.method=="POST":
        upi_id = request.POST.get('upi_id')
        upi_pin = request.POST.get('upi_pin')

        pin = request.POST.get('pin')
        if pin==upi_pin:
            upi_amount = request.POST.get('upi_amount')
            print("success")
            return render(request, 'upi-accounts-successfully.html',{'upi_id':upi_id,'upi_amount':upi_amount,'upi_pin':upi_pin,'pin':pin})
        else:
            return redirect("invalid-pin")
def upi_accounts_success(request):
    return render(request,'upi-accounts-successfully.html')

def mobile_recharge(request):
    state = States.objects.all()
    operator = Operators.objects.filter(type='mobile')
    return render(request, 'mobile-recharge.html', {'all_operator': operator, 'all_states': state})

def recharge_plans(request):
    if request.method=="POST":
        operator=request.POST.get('operator_id')
        plan=Plans.objects.filter(operator_id=operator)
        mobile = request.POST.get('number')
        state_id=request.POST.get('state')
        plan_id = request.POST.get('plan_id')
        recharge_amount = request.POST.get('amount')

        return render(request,'mobile-recharge-plans.html',{'all_plans':plan,'mobile':mobile,'state_id':state_id,'plan_id':plan_id,'recharge_amount':recharge_amount})

def mobile_recharge_upi(request):
    if request.method=="POST":
        operator=request.POST.get('operator_id')
        plan=Plans.objects.filter(operator_id=operator)
        mobile = request.POST.get('number')
        state_id=request.POST.get('state')
        upi_accounts=Upi_Accounts.objects.filter(mobile="6281852234")
        plan_id=request.POST.get('plan_id')
        recharge_amount=request.POST.get('amount')
        return render(request, 'mobile-recharge-upi-accounts.html', {'all_plans': plan, 'mobile': mobile, 'state_id': state_id,'all_upi':upi_accounts,'plan_id':plan_id,'recharge_amount':recharge_amount})

def recharge_pin(request):
    if request.method=="POST":
        operator = request.POST.get('operator_id')
        plan = Plans.objects.filter(operator_id=operator)
        mobile = request.POST.get('number')
        state_id = request.POST.get('state')
        upi_accounts = Upi_Accounts.objects.filter(mobile="6281852234")
        plan_id = request.POST.get('plan_id')
        recharge_amount = request.POST.get('amount')
        upi_id = request.POST.get('upi_id')
        return render(request, 'recharge-pin.html',{'all_plans': plan, 'mobile': mobile, 'state_id': state_id, 'all_upi': upi_accounts,'plan_id':plan_id,'recharge_amount':recharge_amount,'upi_id':upi_id})

def recharge_pay(request):
    if request.method=="POST":
        operator = request.POST.get('operator_id')
        plan = Plans.objects.filter(operator_id=operator)
        mobile = request.POST.get('number')
        state_id = request.POST.get('state')
        upi_accounts = Upi_Accounts.objects.filter(mobile="6281852234")
        plan_id = request.POST.get('plan_id')
        recharge_amount = request.POST.get('amount')
        upi_id = request.POST.get('upi_id')
        return render(request, 'recharge-pin.html',{'all_plans': plan, 'mobile': mobile, 'state_id': state_id, 'all_upi': upi_accounts,'plan_id':plan_id,'recharge_amount':recharge_amount,'upi_id':upi_id})


def process_to_details(request):
    if request.method == "POST":
        mobile = request.POST.get('number')
        state_id = request.POST.get('state_id')
        plan_id = request.POST.get('plan_id')
        plan = Plans.objects.filter(id=plan_id).first()
        opt_id=plan.operator_id
        pln_name= plan.plan_name
        print('plan',plan.operator_id)
        print('plan name', plan.plan_name)
        operator = Operators.objects.filter(id=opt_id).first()
        operator_name=operator.operators
        recharge_amount = request.POST.get('amount')
        upi_id = request.POST.get('upi_id')
        pin= request.POST.get('pin')
        upi_accounts = Upi_Accounts.objects.filter(upi_id=upi_id).first()
        print(pin)
        print(upi_accounts.pin)
        if int(pin) == upi_accounts.pin:
            user = Users.objects.filter(mobile=mobile).first()
            if mobile==user.mobile:
                user_id = user.id
                print("user_id", user_id)
                print(user.name)
                names = user.name
                print("success")
                if int(upi_accounts.amount) >= int(recharge_amount) and int(recharge_amount)>=0:
                    amount = int(upi_accounts.amount) - int(recharge_amount)
                    print(amount)
                    Upi_Accounts.objects.filter(upi_id=upi_id).update(amount=amount)
                    Recharge.objects.create(user_id=user_id,user_name=names, amount=recharge_amount, upi_id=upi_id,
                                            operator_id=opt_id,operator_name=operator_name, plan_id=plan_id, plan_name=pln_name,
                                            status="success", type="mobile", Datetime=datetime.now())
                    return render(request, 'recharge-successfully.html',
                                  {'all_plans': plan, 'mobile': mobile, 'state_id': state_id,
                                   'plan_id': plan_id, 'recharge_amount': recharge_amount, 'upi_id': upi_id,
                                   'pin_no': pin, "name": names})
                else:
                    return redirect("insufficient-fund")
            else:
                return HttpResponse("Invalid mobile number.")
        else:
            return redirect("invalid-pin")

    return HttpResponse("Invalid request method.")


def recharge_success(request):
    # if request.method=='POST':
        operator = request.POST.get('operator_id')
        plan = Plans.objects.filter(operator_id=operator)
        mobile = request.GET.get('number')
        state_id = request.POST.get('state')
        upi_accounts = Upi_Accounts.objects.filter(mobile="6281852234")
        plan_id = request.POST.get('plan_id')
        recharge_amount = request.POST.get('amount')
        upi_id = request.POST.get('upi_id')
        pin = request.POST.get('pin')
        return render(request, 'recharge-successfully.html',
                      {'all_plans': plan, 'mobile': mobile, 'state_id': state_id, 'all_upi': upi_accounts,
                       'plan_id': plan_id, 'recharge_amount': recharge_amount, 'upi_id': upi_id, 'pin_no': pin})

def dth_recharge(request):
    state = States.objects.all()
    operator = Operators.objects.filter(type='dth')
    return render(request, 'dth-recharge.html', {'all_operator': operator, 'all_states': state})


def dth_recharge_plans(request):
    if request.method == "POST":
        operator = request.POST.get('operator_id')
        plan = Plans.objects.filter(operator_id=operator)
        subscriber = request.POST.get('subscriber')
        state_id = request.POST.get('state')
        plan_id = request.POST.get('plan_id')
        recharge_amount = request.POST.get('amount')

        return render(request, 'dth-recharge-plans.html',
                      {'all_plans': plan, 'subscriber_id': subscriber, 'state_id': state_id, 'plan_id': plan_id,
                       'recharge_amount': recharge_amount})

def dth_upi(request):
    if request.method == "POST":
        operator = request.POST.get('operator_id')
        plan = Plans.objects.filter(operator_id=operator)
        subscriber = request.POST.get('subscriber')
        state_id = request.POST.get('state')
        upi_accounts = Upi_Accounts.objects.filter(mobile="6281852234")
        plan_id = request.POST.get('plan_id')
        recharge_amount = request.POST.get('amount')
        return render(request, 'dth-upi-accounts.html',
                      {'all_plans': plan, 'subscriber_id': subscriber, 'state_id': state_id, 'all_upi': upi_accounts,
                       'plan_id': plan_id, 'recharge_amount': recharge_amount})


def dth_pin(request):
    if request.method=="POST":
        operator = request.POST.get('operator_id')
        plan = Plans.objects.filter(operator_id=operator)
        subscriber = request.POST.get('subscriber')
        state_id = request.POST.get('state')
        upi_accounts = Upi_Accounts.objects.filter(mobile="6281852234")
        plan_id = request.POST.get('plan_id')
        recharge_amount = request.POST.get('amount')
        upi_id = request.POST.get('upi_id')
        return render(request, 'dth-pin.html',{'all_plans': plan, 'subscriber_id': subscriber, 'state_id': state_id, 'all_upi': upi_accounts,'plan_id':plan_id,'recharge_amount':recharge_amount,'upi_id':upi_id})


def process_to_dth(request):
    if request.method == "POST":
        subscriber = request.POST.get('subscriber')
        state_id = request.POST.get('state_id')
        plan_id = request.POST.get('plan_id')
        plan = Plans.objects.filter(id=plan_id).first()
        opt_id = plan.operator_id
        pln_name = plan.plan_name
        print('plan', plan.operator_id)
        print('plan name', plan.plan_name)
        operator = Operators.objects.filter(id=opt_id).first()
        operator_name = operator.operators
        recharge_amount = request.POST.get('amount')
        upi_id = request.POST.get('upi_id')
        pin = request.POST.get('pin')
        upi_accounts = Upi_Accounts.objects.filter(upi_id=upi_id).first()
        print(upi_accounts.pin)
        print(pin)
        if int(pin) == upi_accounts.pin:
            user = Billers.objects.filter(service_no=subscriber).first()
            if subscriber==user.service_no:
                user_id = user.id
                print("user_id", user_id)
                print(user.name)
                names = user.name
                if int(upi_accounts.amount) >= int(recharge_amount):
                    amount = int(upi_accounts.amount) - int(recharge_amount)
                    print(amount)
                    Upi_Accounts.objects.filter(upi_id=upi_id).update(amount=amount)
                    Recharge.objects.create(user_id=user_id,user_name=names, amount=recharge_amount, upi_id=upi_id, operator_id=opt_id,
                                            operator_name=operator_name, plan_id=plan_id, plan_name=pln_name, status="success", type="dth",
                                            Datetime=datetime.now())
                    return render(request, 'dth-successfully.html',
                                  {'all_plans': plan, 'subscriber_id': subscriber, 'state_id': state_id,
                                   'plan_id': plan_id, 'recharge_amount': recharge_amount, 'upi_id': upi_id,
                                   'pin_no': pin,
                                'user_name': names})
                else:
                    return redirect("insufficient-fund")
            else:
                return HttpResponse("Invalid Service number.")
        else:
            return redirect("invalid-pin")

    return HttpResponse("Invalid request method.")

def loan_animation(request):
    return render(request,'loan-animation.html')


def electricity(request):
    state = States.objects.all()
    electric = Operators.objects.filter(type='electricity')
    return render(request, 'electricity.html',
                  {'all_board': electric, 'all_states': state})


def electricity_pay(request):
    if request.method=="POST":
        state_id = request.POST.get('state')
        operator = request.POST.get('operator_id')
        subscriber = request.POST.get('service_no')
        bill=Billers.objects.filter(service_no=subscriber).first()
        bill_amount=bill.amount
        print(bill.amount)
        user_id=bill.id
        user_name=bill.name
        print("id",bill.id)
        print("name", bill.name)
        return render(request, 'electricity-pay.html',
                          {'operator_id':operator,'state_id': state_id, 'service_no': subscriber,'bill_amount':bill_amount,'user_id':user_id,'user_name':user_name})

def electricity_upi(request):
    if request.method == "POST":
        state_id = request.POST.get('state')
        operator = request.POST.get('operator_id')
        subscriber = request.POST.get('service_no')
        amount = request.POST.get('amount')
        user_id = request.POST.get('user_id')
        user_name = request.POST.get('user_name')
        upi_accounts = Upi_Accounts.objects.filter(mobile="6281852234")
        return render(request, 'electricity-upi-accounts.html',{'operator_id': operator, 'state_id': state_id, 'service_no': subscriber,'bill_amount':amount,'all_upi':upi_accounts,'user_id':user_id,'user_name':user_name})


def electricity_pin(request):
    if request.method == "POST":
        state_id = request.POST.get('state')
        operator = request.POST.get('operator_id')
        subscriber = request.POST.get('service_no')
        amount = request.POST.get('amount')
        upi_id = request.POST.get('upi_id')
        user_name = request.POST.get('user_name')
        user_id = request.POST.get('user_id')
        pin = request.POST.get('pin')
        return render(request,'electricity-pin.html',{'operator_id': operator, 'state_id': state_id, 'service_no': subscriber,'bill_amount':amount,'upi_id':upi_id,'pin_no':pin,'user_id':user_id,'user_name':user_name})

def process_to_electricity(request):
    if request.method == "POST":
        state_id = request.POST.get('state')
        operator = request.POST.get('operator_id')
        subscriber = request.POST.get('service_no')
        amount = request.POST.get('amount')
        user_id = request.POST.get('user_id')
        user_name = request.POST.get('user_name')
        upi_id = request.POST.get('upi_id')
        print(operator)
        opt = Operators.objects.filter(id=operator).first()
        operator_name = opt.operators
        print(operator_name)
        pin = request.POST.get('pin')
        accounts = Upi_Accounts.objects.filter(upi_id=upi_id).first()
        print(pin)
        print(accounts.pin)
        if int(pin)==accounts.pin:
            print(accounts.amount)
            if int(accounts.amount) >= int(amount):
                bill_amount = int(accounts.amount) - int(amount)
                print(bill_amount)
                Upi_Accounts.objects.filter(upi_id=upi_id).update(amount=bill_amount)
                Recharge.objects.create(user_id=user_id, user_name=user_name, amount=amount, upi_id=upi_id,
                                        operator_id=operator,
                                        operator_name=operator_name,
                                        status="success", type="electricity",
                                        Datetime=datetime.now())
                return render(request, 'electricity-bill-successfully.html',
                              {'operator_id': operator, 'state_id': state_id, 'service_no': subscriber,
                               'bill_amount': amount,
                               'upi_id': upi_id, 'pin_no': pin, 'user_id': user_id, 'user_name': user_name})
            else:
                return redirect("insufficient-fund")
        else:
            return redirect("invalid-pin")
    return HttpResponse("Invalid request method.")


def electricity_success(request):
    return render(request,'electricity-bill-successfully.html')


def emi_loans(request):
            return render(request, 'loan-emi.html')

def process_to_loans(request):
    if request.method=="POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('mobile')
        pan = request.POST.get('pan_no')
        aadhar = request.POST.get('aadhar_no')
        loan_type = request.POST.get('loan')
        periods = request.POST.get('tenure')
        monthly_salary = request.POST.get('salary')
        address = request.POST.get('address')
        Loans.objects.create(name=name, email=email, mobile=phone, pan_number=pan, aadhar_number=aadhar,
                             loan_type=loan_type, tenure=periods, monthly_salary=monthly_salary, address=address)
        loans = Loans.objects.filter(mobile=phone).first()
        loan_id=loans.id
        print(loans.id)

        return render(request, 'loan-animation.html',
                      {'name': name, 'email': email, 'mobile': phone, 'pan_number': pan, 'aadhar_number': aadhar,
                       'loan_type': loan_type, 'tenure': periods, 'monthly_salary': monthly_salary, 'address': address,'loan_id':loan_id})

def loan_details(request):
    if request.method == 'POST':
        phone = request.POST.get('mobile')
        amount = request.POST.get('loan_amount')
        tenure_months = request.POST.get('tenure')
        interest_rate = request.POST.get('interest_rate')
        loan_id = request.POST.get('loan_id')
        monthly_emi = request.POST.get('monthly_emi')
        total_repayment =request.POST.get('total_emi')

        loans=Loans.objects.filter(id=loan_id).update(loan_amount=amount,status="pending",tenure = tenure_months,monthly_emi = monthly_emi,total_emi = total_repayment,interest=interest_rate+"%")
        loans_date=Loans.objects.get(id=loan_id)
        print(loans_date.tenure)

        emi_schedule=[]
        for i in range(1,loans_date.tenure+1):
            loans_id=loans_date.id
            user_id=loans_date.id
            emi=loans_date.monthly_emi
            print(loans_date.monthly_emi)
            today = datetime.now()
            current_month = today.month
            month_number = (current_month + i - 1) % 12 + 1

            current_year = today.year + (today.month + i - 1) // 12
            day = today.strftime("%d")
            date = str(day) + "/" + str(month_number) + "/" + str(current_year)
            print(date)
            loan_emi=Loan_Emi.objects.create(loan_id=loans_id,emi_amount=emi,due_amount=emi,due_date=date,status="pending",user_id=user_id)

            emi_schedule.append(date)
        start_date=emi_schedule[0]
        end_date=emi_schedule[-1]
        print("start_date",start_date)
        print("end_date", end_date)
        all_emi = Loan_Emi.objects.filter(loan_id=loan_id)
        print(all_emi)

        return render(request,'loan-approval.html',{'mobile':phone,'loan_amount':amount,'tenure':tenure_months,'monthly_emi':monthly_emi,
            'total_emi':total_repayment,'loans':loans,'loan_id':loan_id,'interest':interest_rate,'start_date':start_date,'end_date': end_date,'emi':emi,'loan_emi':loan_emi,'all_emi':all_emi})

def loan_status(request):
    if request.method == 'POST':
        interest_rate = request.POST.get('interest_rate')
        phone = request.POST.get('mobile')
        loan_id = request.POST.get('loan_id')
        approval=Loans.objects.filter(id=loan_id).update(status="approval")
        loans = Loans.objects.filter(id=loan_id).first()
        amount = loans.loan_amount
        tenure = loans.tenure
        loan_type = loans.loan_type
        status = loans.status
        print(status)
        return render(request, 'loan-submitted.html', {'loan_id': loan_id,'phone':phone,'loan_amount':amount,'tenure':tenure,'loan_type':loan_type,'status':status,'approval':approval,'interest':interest_rate})

def loan_approval(request):
        return render(request,'loan-approval.html')

def loans_view(request):
    interest_rate = request.POST.get('interest_rate')
    loans = Loans.objects.all()
    return render(request, 'loans-view.html', {'all_loans': loans,'interest':interest_rate})

def my_loan(request):
    if request.method=="POST":
       interest_rate = request.POST.get('interest_rate')
       mobile = request.POST.get('mobile')
       loans = Loans.objects.get(mobile=mobile)
       loan_id=loans.id
       loan_type=loans.loan_type
       amount=loans.loan_amount
       tenure=loans.tenure
       status=loans.status
       monthly_emi=loans.monthly_emi
       print(monthly_emi)
       loan_emi = Loan_Emi.objects.filter(loan_id=loan_id)
       all_loans=Loan_Payment_History.objects.filter(loan_id=loan_id)
       my_id = request.POST.get('my_id')
       return render(request,'my-loan.html',{'mobile':mobile,'loans':loans,'loan_id':loan_id,
                                             'loan_type':loan_type,'loan_amount':amount,'tenure':tenure,'status':status,'all_emi':loan_emi,"my_id":my_id,'interest':interest_rate,'all_loans':all_loans,'emi_amount':monthly_emi})




def loan_upi(request):
    interest_rate = request.POST.get('interest_rate')
    mobile = request.POST.get('mobile')
    loan_id = request.POST.get('loan_id')
    my_id=request.POST.get('my_id')
    upi_id = request.POST.get('upi_id')
    upi_accounts = Upi_Accounts.objects.filter(mobile="6281852234")
    return render(request,'loan-upi-accounts.html',{'all_upi':upi_accounts,'mobile':mobile,'loan_id':loan_id,'upi_id':upi_id,"my_id":my_id,'interest':interest_rate})

def loan_emi_pin(request):
    if request.method=="POST":
        interest_rate = request.POST.get('interest_rate')
        upi_id = request.POST.get('upi_id')
        mobile = request.POST.get('mobile')
        my_id = request.POST.get('my_id')
        loan_id = request.POST.get('loan_id')
        upi_accounts = Upi_Accounts.objects.filter(upi_id=upi_id).first()
        pin_no = upi_accounts.pin
        amount=upi_accounts.amount
        print(amount)
        return render(request,'loan-emi-pin.html',{'all_upi':upi_accounts,'upi_id':upi_id,'upi_pin':pin_no,'mobile':mobile,'loan_id':loan_id,'amount':amount,"my_id":my_id,'interest':interest_rate})

def emi_pin_no(request):
    if request.method=="POST":
        interest_rate = request.POST.get('interest_rate')
        mobile = request.POST.get('mobile')
        loan_id = request.POST.get('loan_id')
        upi_id = request.POST.get('upi_id')
        pin = request.POST.get('pin')
        my_id = request.POST.get('my_id')
        amount = request.POST.get('amount')
        upi_pin = request.POST.get('upi_pin')
        my_loan=Loans.objects.filter(id=loan_id).first()
        loan_amount=my_loan.loan_amount
        total_emi=my_loan.total_emi
        print('loan_amount',loan_amount)
        if pin==upi_pin:
            loan = Loan_Emi.objects.filter(loan_id=loan_id).first()
            if loan:
                emi_amount = loan.emi_amount
                due_date = loan.due_date
                print("Due Date:", due_date)

                if int(amount) >= int(emi_amount):
                    paid_amount = int(amount) - int(emi_amount)
                    print("Paid Amount:", paid_amount)
                    due_amount=int(total_emi)-int(emi_amount)
                    updated = Upi_Accounts.objects.filter(upi_id=upi_id).update(amount=paid_amount)
                    print("UPI Update Status:", updated)
                    Loan_Emi.objects.filter(id=my_id).update(upi_id=upi_id,due_amount="0",status="paid")
                    Loan_Payment_History.objects.create(loan_id=loan_id,date=datetime.now(),loan_amount=loan_amount,monthly_emi=emi_amount,total_emi=total_emi,paid_amount=emi_amount,due_amount=due_amount,status='completed')
                else:
                    print("Amount is greater than EMI amount. Not updating.")
                    return redirect("insufficient-fund")
            else:
                print("Loan not found.")
            return redirect('loans-view')
        else:
            return redirect("invalid-pin")

def part_payments(request):
    if request.method=="POST":
       mobile = request.POST.get('mobile')
       pre_amount = request.POST.get('preamount')
       loans = Loans.objects.get(mobile=mobile)
       loan_id=loans.id
       loan_type=loans.loan_type
       amount=loans.loan_amount
       tenure=loans.tenure
       status=loans.status
       loan = Loan_Emi.objects.filter(loan_id=loan_id,status="pending")
       print("Pending Loan Count:", loan.count())
       remaining = 0
       for loan in loan:
           remaining += int(loan.emi_amount)

       print("Remaining balance:", remaining)

       loan = Loan_Emi.objects.filter(loan_id=loan_id, status="paid")
       print("Pending Loan Count:", loan.count())
       pre_pending = 0
       for loan in loan:
           pre_pending += int(loan.emi_amount)
       print("Total Pending EMI Amount:", pre_pending)

       my_id = request.POST.get('my_id')
       return render(request,'part-payments.html',{'mobile':mobile,'loans':loans,'loan_id':loan_id,
                                             'loan_type':loan_type,'loan_amount':amount,'tenure':tenure,
                                            'status':status,'all_emi':loan,"my_id":my_id,'remaining_balance':remaining,
                                                   'pre_pending':pre_pending,'pre_amount':pre_amount})


def part_payment_upi(request):
    if request.method == "POST":
        mobile = request.POST.get('mobile')
        pre_amount = request.POST.get('preamount')
        upi_id = request.POST.get('upi_id')
        upi_accounts = Upi_Accounts.objects.filter(mobile="6281852234")
        return render(request, 'part-payment-upi-accounts.html', {'upi_id': upi_id, 'all_upi': upi_accounts,'pre_amount':pre_amount,'mobile':mobile})


def part_payment_pin(request):
    if request.method == "POST":
        mobile = request.POST.get('mobile')
        upi_id = request.POST.get('upi_id')
        pin = request.POST.get('pin')
        pre_amount = request.POST.get('preamount')
        upi_accounts = Upi_Accounts.objects.filter(upi_id=upi_id).first()
        pin_no = upi_accounts.pin
        print(pin_no)
        upi_amount = upi_accounts.amount
        print(upi_amount)
        return render(request, 'part-payment-pin.html', {'mobile':mobile,'upi_id': upi_id,'pin_no':pin,'pre_amount':pre_amount,'upi_pin':pin_no,'upi_amount':upi_amount})

def part_payment_pin_no(request):
    if request.method == "POST":
        mobile = request.POST.get('mobile')
        my_id = request.POST.get('my_id')
        pre_amount = request.POST.get('preamount')
        upi_id = request.POST.get('upi_id')
        pin = request.POST.get('pin')
        print(pin)
        upi_amount = request.POST.get('upi_amount')
        upi_pin = request.POST.get('upi_pin')
        print('upi_amount',upi_amount)
        print('upi_pin',upi_pin)
        loans = Loans.objects.get(mobile=mobile)
        loan_id = loans.id
        print('loan_id',loan_id)
        monthly_emi = loans.monthly_emi
        print('monthly_emi', monthly_emi)
        loan_type = loans.loan_type
        loan_amount = loans.loan_amount
        total_emi=loans.total_emi
        tenure = loans.tenure
        status = loans.status
        loan_history = Loan_Payment_History.objects.filter(loan_id=loan_id).first()
        loan_due_amount=loan_history.due_amount
        print('loan_due_amount',loan_due_amount)
        loan = Loan_Emi.objects.filter(loan_id=loan_id, status="pending")
        total_months= loan.count()
        print("Pending Loan Count:",total_months)
        remaining = 0
        for loan in loan:
            remaining += int(loan.emi_amount)

        print("Remaining balance:", remaining)
        loan = Loan_Emi.objects.filter(loan_id=loan_id, status="paid")
        paid_count=loan.count()
        print("Pending Loan Count:", loan.count())
        pre_pending = 0
        for loan in loan:
            pre_pending += int(loan.emi_amount)
        print("Total Pending EMI Amount:", pre_pending)
        unpaid_amount=int(remaining)-int(pre_amount)
        print("balance",unpaid_amount)
        paid_months=int(pre_amount)/int(loan.emi_amount)
        print("paid_months",round(paid_months))
        emi_amount=total_months-paid_months
        print("remaining months",math.floor(emi_amount))
        new_amount = int(monthly_emi) * math.floor(paid_months)
        print("new amount",new_amount)
        due_amount = int(pre_amount) - int(new_amount)
        print("remaining due amount", due_amount)

        emi = Loan_Emi.objects.filter(loan_id=loan_id, status="pending").first()

        emi_id =emi.id
        print("emi_id",emi_id)
        if pin==upi_pin:
            if int(upi_amount) >= int(pre_amount):
                paid_amount = int(upi_amount) - int(pre_amount)
                print("Paid Amount:", paid_amount)
                updated = Upi_Accounts.objects.filter(upi_id=upi_id).update(amount=paid_amount)
                print("UPI Update Status:", updated)
                Loan_Emi.objects.filter(id=emi_id).update(due_amount=0, status="paid", upi_id=upi_id)
            else:
                return redirect("insufficient-fund")
            emi_loan = Loan_Emi.objects.filter(loan_id=loan_id, status="pending").order_by('id').first()
            id = emi_loan.id
            emi_loan_amount = emi_loan.emi_amount
            print(id)
            remaining_amount = int(emi_loan_amount) - due_amount
            print(remaining_amount)
            loan_pending_amount=int(loan_due_amount)-int(pre_amount)
            Loan_Emi.objects.filter(id=id).update(due_amount=remaining_amount)
            Loan_Payment_History.objects.create(loan_id=loan_id, date=datetime.now(), loan_amount=loan_amount,
                                                monthly_emi=monthly_emi, total_emi=total_emi,paid_amount=pre_amount, due_amount=loan_pending_amount,
                                                status='completed')

            return render(request, 'loan-emi-successfully.html',
                          {'mobile': mobile, 'upi_id': upi_id, 'amount': upi_amount,
                           'pre_amount': pre_amount, 'loans': loans, 'loan_id': loan_id,
                           'loan_type': loan_type, 'loan_amount': loan_amount, 'tenure': tenure,
                           'status': status, 'all_emi': loan, "my_id": my_id, 'remaining_balance': remaining,
                         'pre_pending': pre_pending,'unpaid_amount':unpaid_amount,'paid_count':paid_count})

        else:
           return redirect("invalid-pin")

    return HttpResponse("Invalid request method.")

def pre_close(request):
    if request.method=="POST":
        mobile = request.POST.get('mobile')
        loan_id = request.POST.get('loan_id')
        tenure = request.POST.get('tenure')
        loans=Loans.objects.filter(mobile=mobile).first()
        loan_amount=loans.loan_amount
        emi_amount = loans.monthly_emi
        print(emi_amount)
        lone_interest=loans.interest
        loan_type=loans.loan_type
        print('lone_interest',lone_interest)
        loan = Loan_Emi.objects.filter(loan_id=loan_id, status="paid")
        paid_count = loan.count()
        print("Paid Loan Count:", paid_count)
        loans = Loan_Emi.objects.filter(loan_id=loan_id, status="pending")
        pending_count = loans.count()
        loan_emi=Loan_Emi.objects.filter(loan_id=loan_id, status="pending").first()
        due_amount=loan_emi.due_amount
        print(due_amount)

        print("Pending Loan Count:", pending_count)
        remaining = 0
        for loan in loans:
            remaining += int(loan.due_amount)
        print("Remaining balance:", remaining)

        return render(request, 'pre-close.html', {'loan_id': loan_id,'mobile':mobile,'paid_count':paid_count,
                                                  'tenure':tenure,'lone_interest':lone_interest,'remaining_balance':remaining,'loan_type':loan_type,'loan_amount':loan_amount,'emi_amount':emi_amount})
def pre_close_upi(request):
    if request.method == "POST":
        loan_id = request.POST.get('loan_id')
        emi_amount = request.POST.get('amount')
        loan_type = request.POST.get('loan_type')
        mobile = request.POST.get('mobile')
        paid_count = request.POST.get('count')
        remaining_balance=request.POST.get('balance')
        upi_accounts = Upi_Accounts.objects.filter(mobile="6281852234")

        return render(request, 'pre-close-upi-accounts.html', {'all_upi': upi_accounts, 'mobile': mobile,'remaining_balance':remaining_balance,'loan_id': loan_id,'emi_amount':emi_amount,'loan_type':loan_type,'paid_count':paid_count})


def pre_close_pin(request):
    if request.method == "POST":
        loan_id = request.POST.get('loan_id')
        loan_type = request.POST.get('loan_type')
        mobile = request.POST.get('mobile')
        emi_amount = request.POST.get('amount')
        paid_count = request.POST.get('count')
        pin = request.POST.get('pin')
        print(pin)
        remaining_balance = request.POST.get('balance')
        upi_id = request.POST.get('upi_id')
        upi = Upi_Accounts.objects.filter(upi_id=upi_id).first()
        upi_pin = upi.pin
        upi_amount = upi.amount
        print(upi_amount)
        print(upi_pin)
        return render(request, 'pre-close-pin.html', {'loan_id':loan_id,'emi_amount':emi_amount,'mobile': mobile, 'pin': pin, 'upi_id': upi_id,'remaining_balance':remaining_balance,'loan_type':loan_type,'upi_pin':upi_pin,'upi_amount':upi_amount,'paid_count':paid_count})

def pre_closer_pin(request):
    if request.method == "POST":
        loan_id = request.POST.get('loan_id')
        loan_type = request.POST.get('loan_type')
        mobile = request.POST.get('mobile')
        emi_amount =request.POST.get('amount')
        pin = request.POST.get('pin')
        upi_id = request.POST.get('upi_id')
        loans = Loans.objects.get(mobile=mobile)
        loan_id = loans.id
        print('loan_id', loan_id)
        monthly_emi = loans.monthly_emi
        print('monthly_emi', monthly_emi)
        loan_type = loans.loan_type
        loan_amount = loans.loan_amount
        total_emi = loans.total_emi
        loan_history = Loan_Payment_History.objects.filter(loan_id=loan_id).first()
        loan_due_amount = loan_history.due_amount
        print('loan_due_amount', loan_due_amount)
        paid_count = request.POST.get('count')
        remaining_balance = request.POST.get('balance')
        print(remaining_balance)
        print(pin)
        upi_pin=request.POST.get('upi_pin')
        upi_amount = request.POST.get('upi_amount')
        if pin == upi_pin:
            if int(upi_amount)>=int(remaining_balance):
                total_paid = int(upi_amount) - int(remaining_balance)
                print(total_paid)
                Upi_Accounts.objects.filter(upi_id=upi_id).update(amount=total_paid)
                Loan_Emi.objects.filter(loan_id=loan_id, status="pending").update(upi_id=upi_id,due_amount=0,status="paid")
                Loan_Payment_History.objects.create(loan_id=loan_id, date=datetime.now(), loan_amount=loan_amount,
                                                    monthly_emi=monthly_emi, total_emi=total_emi,
                                                    paid_amount=remaining_balance, due_amount=0,
                                                    status='completed')
                Loans.objects.filter(id=loan_id).update(status="completed")
                return render(request, 'pre-close-successfully.html', {'loan_id':loan_id,'emi_amount':emi_amount,'mobile': mobile, 'pin': pin, 'upi_id': upi_id,'remaining_balance':remaining_balance,'loan_type':loan_type,'upi_pin':upi_pin,'upi_amount':upi_amount,'paid_count':paid_count,'status':"completed"})
            else:
                return redirect("insufficient-fund")
        else:
            return redirect("invalid-pin")
    return HttpResponse("Invalid request method.")

def pre_close_success(request):
        return render(request,'pre-close-successfully.html')

def recharge_history(request):
    all_recharge=Recharge.objects.all()
    return render(request,'recharge-history.html',{'all_recharge':all_recharge})

def transfer(request):
    # if request.method =="POST":
        mobile=request.POST.get('mobile')
        amount = request.POST.get('amount')
        return render(request,'transfer-money.html',{'mobile':mobile,'amount':amount})

def transfer_money_upi(request):
     if request.method =="POST":
         mobile = request.POST.get('mobile')
         amount = request.POST.get('amount')
         upi_accounts = Upi_Accounts.objects.filter(mobile="6281852234")
         return render(request, 'transfer-money-upi-accounts.html', {'all_upi': upi_accounts,'mobile':mobile,'amount':amount})


def transfer_pin(request):
    if request.method == "POST":
        mobile = request.POST.get('mobile')
        amount = request.POST.get('amount')
        upi_id = request.POST.get('upi_id')
        upi = Upi_Accounts.objects.filter(upi_id=upi_id).first()
        upi_pin=upi.pin
        print(upi_pin)
        upi_amount=upi.amount
        print(upi_amount)
        sender_upi_mobile=upi.mobile
        print(sender_upi_mobile)
        upi_user_id=upi.user_id
        print(upi_user_id)
        return render(request,'transfer-money-pin.html',{'mobile':mobile,'amount':amount,'upi_id':upi_id,'upi_pin':upi_pin,
                                                         'upi_amount':upi_amount,'sender_mobile':sender_upi_mobile,'user_id':upi_user_id})

def transfer_pin_no(request):
    if request.method == "POST":
        mobile = request.POST.get('mobile')
        amount = request.POST.get('amount')
        upi_id = request.POST.get('upi_id')
        upi_pin = request.POST.get('upi_pin')
        sender_upi_amount=request.POST.get('upi_amount')
        sender_upi_mobile = request.POST.get('sender_mobile')
        upi_user_id = request.POST.get('user_id')
        pin = request.POST.get('pin')
        print(upi_pin)
        print(pin)
        if pin==upi_pin:
            user=Users.objects.filter(mobile=mobile).first()
            receiver_name=user.name
            receiver_id=user.id
            print(receiver_name)
            print(receiver_id)
            users = Users.objects.filter(id=upi_user_id).first()
            sender_name = users.name
            sender_id=users.id
            print(sender_name)
            print(sender_id)
            if int(sender_upi_amount)>=int(amount):
                sender_amount=int(sender_upi_amount)-int(amount)
                print(sender_amount)

                upi=Upi_Accounts.objects.filter(mobile=mobile).first()
                receiver_upi_amount=upi.amount
                receiver_upi_id=upi.upi_id
                print(receiver_upi_amount)
                receiver_amount=int(receiver_upi_amount)+int(amount)
                print(receiver_amount)
                Upi_Accounts.objects.filter(mobile=sender_upi_mobile).update(amount=sender_amount)
                Upi_Accounts.objects.filter(mobile=mobile).update(amount=receiver_amount)
                Payment_History.objects.create(user_id=sender_id,user_name=sender_name,mobile=sender_upi_mobile,amount=amount,type="debit",datetime=datetime.now(),upi_id=upi_id)
                Payment_History.objects.create(user_id=receiver_id,user_name=receiver_name,mobile=mobile,amount=amount,type="credit",datetime=datetime.now(),upi_id=receiver_upi_id)

                return render(request, 'transfer-money-successfully.html',
                      {'mobile': mobile, 'amount': amount, 'upi_id': upi_id, 'upi_pin': upi_pin,
                       'upi_amount':sender_upi_amount,'pin':pin,'sender_mobile':sender_upi_mobile,'user_id':upi_user_id,'receiver_name':receiver_name,'receiver_mobile':mobile,'receiver_amount':amount,})

            else:
                return redirect("insufficient-fund")
        else:
            return redirect("invalid-pin")
    return HttpResponse("Invalid request method.")


def transfer_success(request):
    return render(request,'transfer-money-successfully.html')


def bank_transfers(request):
    return render(request, "bank-transfers.html")


def bank_transfer_self(request):
    if request.method == "POST":
        banks = Bank.objects.all()
        bank_name=request.POST.get('bank_name')
        amount = request.POST.get('amount')

        return render(request, 'bank-transfer-self.html', {'all_names': banks,'bank_name':bank_name,'amount':amount})


def bank_transfer_self_upi(request):
    if request.method == "POST":
        bank_name=request.POST.get('bank_name')
        amount = request.POST.get('amount')
        upi_id = request.POST.get('upi_id')
        upi_accounts = Upi_Accounts.objects.filter(mobile="6281852234")\
            .exclude(bank_name=bank_name)
        upi = Upi_Accounts.objects.filter(mobile="6281852234",bank_name=bank_name).first()
        sender_upi_id=upi.upi_id
        print(sender_upi_id)
        return render(request, 'bank-transfer-self-upi-accounts.html', {'all_upi': upi_accounts,'bank_name':bank_name,'amount':amount,'upi_id':upi_id})


def bank_self_pin(request):
    if request.method == "POST":
        bank_name=request.POST.get('bank_name')
        amount = request.POST.get('amount')
        upi_id = request.POST.get('upi_id')
        pin = request.POST.get('pin')
        upi = Upi_Accounts.objects.filter(upi_id=upi_id).first()
        upi_pin = upi.pin
        user_id=upi.user_id
        add_amount=upi.amount
        upi_mobile=upi.mobile
        print('mobile',upi_mobile)
        print('add_amount',add_amount)
        print('user_id',user_id)
        print('upi_pin',upi_pin)
        accounts = Upi_Accounts.objects.filter(mobile="6281852234",bank_name=bank_name).first()
        sender_amount=accounts.amount
        sender_upi_id=accounts.upi_id
        print('sender_upi_id',sender_upi_id)
        print('sender_amount',sender_amount)
        users=Users.objects.filter(id=user_id).first()
        user_name=users.name
        print('user_name',user_name)
        return render(request, 'bank-self-pin.html',
                      {'bank_name':bank_name,'amount':amount,'upi_pin':upi_pin,'upi_id':upi_id,
                    'user_id':user_id,'add_amount':add_amount,'sender_amount':sender_amount,'user_name':user_name,
                       'pin':pin,'user_mobile':upi_mobile,'sender_upi_id':sender_upi_id})

def bank_self_pin_no(request):
    if request.method == "POST":
        bank_name=request.POST.get('bank_name')
        amount = request.POST.get('amount')
        upi_id = request.POST.get('upi_id')
        pin = request.POST.get('pin')
        upi_pin = request.POST.get('upi_pin')
        user_id = request.POST.get('user_id')
        add_amount = request.POST.get('add_amount')
        sender_upi_id = request.POST.get('sender_upi_id')
        sender_amount = request.POST.get('sender_amount')
        user_name = request.POST.get('user_name')
        user_mobile = request.POST.get('user_mobile')
        if pin==upi_pin:
            if int(sender_amount)>=int(amount):
                transfer_amount = int(sender_amount) - int(amount)
                print('transfer_amount', transfer_amount)
                receiver_amount = int(add_amount) + int(amount)
                print('receiver_amount', receiver_amount)
                Upi_Accounts.objects.filter(mobile="6281852234",upi_id=sender_upi_id).update(amount=transfer_amount)
                Upi_Accounts.objects.filter(upi_id=upi_id).update(amount=receiver_amount)
                Payment_History.objects.create(user_id=user_id,user_name=user_name,mobile=user_mobile,upi_id=upi_id,amount=amount,datetime=datetime.now(),type="credit")
                Payment_History.objects.create(user_id=user_id,user_name=user_name,mobile=user_mobile,upi_id=sender_upi_id,amount=amount,datetime=datetime.now(),type="debit")

                return render(request,'bank-self-successfully.html',{'bank_name':bank_name,'amount':amount,'upi_pin':upi_pin,'upi_id':upi_id,
                    'user_id':user_id,'add_amount':add_amount,'sender_amount':sender_amount,'user_name':user_name,'pin':pin,'user_mobile':user_mobile,'sender_upi_id':sender_upi_id})
            else:
                return redirect("insufficient-fund")
        else:
            return redirect("invalid-pin")
    return HttpResponse("Invalid request method.")


def bank_self_success(request):
    return render(request, 'bank-self-successfully.html')


def bank_other_account(request):
    if request.method == "POST":
        banks = Bank.objects.all()
        bank_name = request.POST.get('bank_name')
        amount = request.POST.get('amount')
        account_no=request.POST.get('account_no')
        ifsc_code=request.POST.get('ifsc_code')
        return render(request, 'bank-other-account.html', {'all_names': banks,'bank_name':bank_name,'amount':amount,
                                                           'account_no':account_no,'ifsc_code':ifsc_code})


def bank_other_upi(request):
    if request.method == "POST":
        bank_name = request.POST.get('bank_name')
        amount = request.POST.get('amount')
        upi_id = request.POST.get('upi_id')
        account_no=request.POST.get('account_no')
        ifsc_code=request.POST.get('ifsc_code')
        upi_accounts = Upi_Accounts.objects.filter(mobile="6281852234")
        return render(request, 'bank-other-upi-accounts.html', {'all_upi': upi_accounts,'bank_name':bank_name,'amount':amount,
                                                           'account_no':account_no,'ifsc_code':ifsc_code,'upi_id':upi_id})


def bank_other_account_pin(request):
    if request.method == "POST":
        bank_name = request.POST.get('bank_name')
        amount = request.POST.get('amount')
        upi_id = request.POST.get('upi_id')
        account_no=request.POST.get('account_no')
        ifsc_code=request.POST.get('ifsc_code')
        pin = request.POST.get('pin')
        upi = Upi_Accounts.objects.filter(upi_id=upi_id).first()
        upi_pin=upi.pin
        print(upi_pin)
        upi_amount=upi.amount
        print(upi_amount)
        upi_user_id=upi.user_id
        upi_mobile=upi.mobile
        return render(request, 'bank-other-account-pin.html', {'bank_name':bank_name,'amount':amount,
                                                           'account_no':account_no,'ifsc_code':ifsc_code,'upi_id':upi_id,
                                                               'upi_pin':upi_pin,'pin':pin,'upi_amount':upi_amount,'upi_user_id':upi_user_id,'upi_mobile':upi_mobile})
def bank_other_account_pin_no(request):
    if request.method == "POST":
        bank_name = request.POST.get('bank_name')
        amount = request.POST.get('amount')
        upi_id = request.POST.get('upi_id')
        account_no=request.POST.get('account_no')
        ifsc_code=request.POST.get('ifsc_code')
        upi_pin = request.POST.get('upi_pin')
        upi_amount = request.POST.get('upi_amount')
        pin = request.POST.get('pin')
        print(pin)
        print(upi_pin)
        if pin==upi_pin:
            account = Upi_Accounts.objects.filter(account_number=account_no).first()
            upi_account_no = account.account_number
            print(upi_account_no)
            print(account_no)
            if account_no == upi_account_no:
                user_id = account.user_id
                user_upi_id = account.upi_id
                user_upi_amount=account.amount
                print(user_upi_amount)
                print(user_upi_id)
                print(user_id)
                user = Users.objects.filter(id=user_id).first()
                user_name = user.name
                user_mobile=user.mobile
                print(user_name)
                if int(upi_amount)>=int(amount):
                    sender_amount=int(upi_amount)-int(amount)
                    receiver_amount=int(user_upi_amount)+int(amount)
                    Upi_Accounts.objects.filter(upi_id=upi_id).update(amount=sender_amount)
                    Upi_Accounts.objects.filter(account_number=account_no).update(amount=receiver_amount)
                    Payment_History.objects.create(user_id=user_id, user_name=user_name, mobile=user_mobile,
                                                   upi_id=user_upi_id, amount=amount, datetime=datetime.now(), type="credit")

                    return render(request, 'bank-other-account-successfully.html', {'bank_name':bank_name,'amount':amount,
                                                           'account_no':account_no,'ifsc_code':ifsc_code,'upi_id':upi_id,
                                                                      'upi_pin':upi_pin,'upi_account_no':upi_account_no,
                                                                                    'pin':pin,'user_name':user_name})
                else:
                    return redirect("insufficient-fund")
            else:
                return HttpResponse("account number wrong")

        else:
            return redirect("invalid-pin")
    return HttpResponse("Invalid request method.")




def bank_other_account_success(request):
    return render(request, 'bank-other-account-successfully.html')


def bank_upi_id(request):
    if request.method=="POST":
        receiver_upi_id=request.POST.get("receiver_upi_id")
        amount=request.POST.get("amount")
        return render(request, 'bank-upi-id.html',{'receiver_upi_id':receiver_upi_id,'amount':amount})


def bank_upi_id_upi_accounts(request):
    if request.method=="POST":
        receiver_upi_id=request.POST.get("receiver_upi_id")
        amount=request.POST.get("amount")
        upi_id=request.POST.get("upi_id")
        upi_accounts = Upi_Accounts.objects.filter(mobile="6281852234")
        return render(request, 'bank-upi-id-upi-accounts.html', {'all_upi': upi_accounts,'receiver_upi_id':receiver_upi_id,'amount':amount,'upi_id':upi_id})


def bank_upi_id_pin(request):
    if request.method=="POST":
        receiver_upi_id=request.POST.get("receiver_upi_id")
        amount=request.POST.get("amount")
        upi_id=request.POST.get("upi_id")
        pin = request.POST.get("pin")
        upi = Upi_Accounts.objects.filter(upi_id=upi_id).first()
        upi_amount=upi.amount
        upi_pin=upi.pin
        print('upi_amount',upi_amount)
        print('upi_pin',upi_pin)
        print(receiver_upi_id)
        account = Upi_Accounts.objects.filter(upi_id=receiver_upi_id).first()
        user_id = account.user_id
        user_upi_amount=account.amount
        print('user_upi_amount',user_upi_amount)
        print('user_id', user_id)
        user=Users.objects.filter(id=user_id).first()
        user_name=user.name
        user_mobile=user.mobile
        print(user_name)
        return render(request, 'bank-upi-id-pin.html',{'receiver_upi_id':receiver_upi_id,
                                                       'amount':amount,'upi_id':upi_id,'upi_pin':upi_pin,
                                                       'upi_amount':upi_amount,'user_id':user_id,'user_name':user_name,
                                                       'user_upi_amount':user_upi_amount,'user_mobile':user_mobile,'pin':pin})

def bank_upi_id_pin_no(request):
    if request.method=="POST":
        receiver_upi_id=request.POST.get("receiver_upi_id")
        amount=request.POST.get("amount")
        upi_id=request.POST.get("upi_id")
        upi_amount = request.POST.get("upi_amount")
        user_id = request.POST.get("user_id")
        user_name = request.POST.get("user_name")
        user_mobile = request.POST.get("user_mobile")
        upi_pin = request.POST.get("upi_pin")
        user_upi_amount = request.POST.get("user_upi_amount")
        pin = request.POST.get("pin")
        if pin==upi_pin:
            if int(upi_amount)>=int(amount):
                sender_amount=int(upi_amount)-int(amount)
                receiver_amount=int(user_upi_amount)+int(amount)
                Upi_Accounts.objects.filter(upi_id=upi_id).update(amount=sender_amount)
                Upi_Accounts.objects.filter(upi_id=receiver_upi_id).update(amount=receiver_amount)
                Payment_History.objects.create(user_id=user_id, user_name=user_name, mobile=user_mobile,
                                           upi_id=receiver_upi_id, amount=amount, datetime=datetime.now(), type="credit")

                return render(request, 'bank-upi-id-successfully.html',{'receiver_upi_id':receiver_upi_id,
                                                       'amount':amount,'upi_id':upi_id,'upi_pin':upi_pin,
                                                        'upi_amount':upi_amount,'pin':pin,'user_id':user_id,'user_name':user_name})
            else:
                return redirect("insufficient-fund")

        else:
            return redirect("invalid-pin")
    return HttpResponse("Invalid request method.")


def bank_upi_id_success(request):
    return render(request, 'bank-upi-id-successfully.html')

def insufficient_fund(request):
    return render(request, 'insufficient-fund.html')

def invalid_pin(request):
    return render(request, 'invalid-pin.html')

def types(request):
    operator = Operators.objects.all()
    return render(request, "types.html", {'all_operator': operator})

def process_register(request):
    name =request.POST.get('user_name')
    mobile=request.POST.get('mobile')
    email=request.POST.get('email')
    password=request.POST.get('password')

    Users.objects.create(name=name,mobile=mobile,email=email,password=password)
    # return HttpResponse(name)
    return redirect('login-page')

def operators(request):
    name=request.POST.get('operator_name')
    type=request.POST.get('type')
    Operators.objects.create(operators=name,type=type)
    # return HttpResponse("its working")
    return redirect('types')

def states(request):
    name=request.POST.get('state_name')
    States.objects.create(names=name)
    # return HttpResponse("its working")
    return redirect('types')

def plans(request):
    operator_id=request.POST.get('operator_id')
    plan_name=request.POST.get('plan_name')
    validity=request.POST.get('validity')
    amount=request.POST.get('amount')
    Plans.objects.create(operator_id=operator_id,plan_name=plan_name,days=validity,amount=amount)
    return redirect('types')



def tranzactions(request):
    return HttpResponse("amount tranzactions")

def account(request):
    return HttpResponse("account page")

def balence(request):
    return HttpResponse("balence page")

def change_pin(request):
    return HttpResponse("change pin")

def loan_amount(request):
    return HttpResponse("loan amount")

def qr_code(request):

    return HttpResponse("QR code generate")
# Create your views here.
