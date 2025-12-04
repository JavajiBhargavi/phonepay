from django.db import models


class Users(models.Model):
    id=models.AutoField(primary_key=True)
    name = models.CharField(max_length=100,null=True)
    mobile = models.CharField(max_length=100,null=True)
    email = models.EmailField(unique=True,null=True)
    password = models.CharField(max_length=100,null=True)

    amount=models.IntegerField(null=True,default=None)
    pin=models.IntegerField(null=True,default=None)
    def _str_(self):
      return self.name

class Upi_Accounts(models.Model):
    id=models.AutoField(primary_key=True)
    user_id = models.IntegerField(null=True)
    mobile = models.CharField(max_length=100,null=True)
    bank_name=models.CharField(max_length=100,null=True)
    upi_id = models.CharField(max_length=100,null=True)
    pin = models.IntegerField(null=True, default=None)
    amount=models.IntegerField(null=True, default=None)
    otp=models.IntegerField(null=True, default=None)
    account_number = models.CharField(max_length=100, null=True)
    def _str_(self):
      return self.name

class States(models.Model):
    id=models.AutoField(primary_key=True)
    names = models.CharField(max_length=100,null=True)
    def _str_(self):
      return self.name

class Recharge(models.Model):
    id=models.AutoField(primary_key=True)
    user_id = models.IntegerField(null=True)
    amount = models.IntegerField(null=True, default=None)
    upi_id = models.CharField(max_length=100,null=True)
    user_name = models.CharField(max_length=100, null=True)
    operator_id = models.IntegerField(null=True)
    operator_name = models.CharField(max_length=100, null=True)
    plan_id = models.IntegerField(null=True)
    plan_name = models.CharField(max_length=100,null=True)
    status = models.CharField(max_length=100,null=True)
    type = models.CharField(max_length=100,null=True)
    Datetime = models.CharField(max_length=100, null=True)
    def _str_(self):
      return self.name

class Plans(models.Model):
    id=models.AutoField(primary_key=True)
    operator_id = models.IntegerField(null=True, default=None)
    plan_name = models.CharField(max_length=100,null=True)
    days = models.CharField(max_length=100,null=True)
    amount = models.IntegerField(null=True, default=None)

    def _str_(self):
      return self.name

class Payment_History(models.Model):
    id=models.AutoField(primary_key=True)
    user_id = models.IntegerField(null=True)
    user_name = models.CharField(max_length=100,null=True)
    mobile = models.CharField(max_length=100,null=True)
    upi_id = models.CharField(max_length=100,null=True)
    amount = models.IntegerField(null=True, default=None)
    datetime = models.CharField(max_length=100, null=True)
    type = models.CharField(max_length=100,null=True)
    def _str_(self):
      return self.name

class Operators(models.Model):
    id=models.AutoField(primary_key=True)
    operators = models.CharField(max_length=100,null=True)
    type = models.CharField(max_length=100,null=True)
    def _str_(self):
      return self.name



class Loans(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100,null=True)
    mobile = models.CharField(max_length=100,null=True)
    email = models.EmailField(unique=True,null=True)
    address = models.CharField(max_length=100,null=True)
    pan_number = models.CharField(max_length=100,null=True)
    aadhar_number = models.CharField(max_length=100,null=True)
    monthly_salary = models.IntegerField(null=True)
    loan_amount = models.FloatField(null=True)
    loan_type = models.CharField(max_length=100,null=True)
    tenure = models.IntegerField(null=True)
    status = models.CharField(max_length=100,null=True)
    monthly_emi = models.FloatField(null=True)
    total_emi = models.FloatField(null=True)
    interest = models.CharField(max_length=100, null=True)
    def _str_(self):
      return self.name

class Loan_Emi(models.Model):
    id = models.AutoField(primary_key=True)
    upi_id = models.CharField(max_length=100, null=True)
    loan_id = models.IntegerField(null=True)
    emi_amount = models.IntegerField(null=True)
    due_amount= models.IntegerField(null=True)
    due_date=models.CharField(max_length=100, null=True)
    status= models.CharField(max_length=100)
    user_id = models.IntegerField(null=True)

    def _str_(self):
      return self.name

class Loan_Payment_History(models.Model):
    id=models.AutoField(primary_key=True)
    loan_id = models.IntegerField(null=True)
    date = models.DateField(null=True)
    loan_amount = models.FloatField(null=True)
    total_emi = models.FloatField(null=True)
    monthly_emi = models.FloatField(null=True)
    paid_amount = models.FloatField(null=True)
    due_amount = models.FloatField(null=True)
    status = models.CharField(max_length=100, null=True)
    def _str_(self):
      return self.name

class Billers(models.Model):
    id=models.AutoField(primary_key=True)
    name = models.CharField(max_length=100,null=True)
    service_no= models.CharField(max_length=100,null=True)
    mobile = models.CharField(max_length=100,null=True)
    operator_id = models.IntegerField(null=True)
    amount = models.IntegerField(null=True, default=None)
    type = models.CharField(max_length=100,null=True)
    def _str_(self):
      return self.name

class Bank(models.Model):
    id=models.AutoField(primary_key=True)
    bank_name = models.CharField(max_length=100,null=True)
    def _str_(self):
      return self.name
# Create your models here.
