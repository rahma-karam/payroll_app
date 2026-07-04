def calculate_bonus (base_salary,performance_rate):
    if(performance_rate==5):
      bonus_amount=(0.2)*base_salary
    
    elif(performance_rate>=3):
       bonus_amount=(0.1)*base_salary
       
    elif(performance_rate<3):
       bonus_amount=(0)*base_salary
    return bonus_amount
def calculate_tax(gross_salary):
    if(gross_salary>7000):
      tax_amount=(0.15)*gross_salary
    
    elif(gross_salary>=3000):
       tax_amount=(0.1)*gross_salary
       
    elif(gross_salary<3000):
       tax_amount=(0)*gross_salary
    return tax_amount
def main_hr_app():
   Name=input("Enter your name ")
   Department=input("Enter your department ")
   base_salary=float(input("Enter your base_salary "))
   performance_rate=int(input("Enter performance_rate "))
   while(base_salary<0):
      print("invalid base_sary,it must be positive")
      base_salary=float(input("Enter your base_salary "))
   while(performance_rate<0 or performance_rate>5 ):
      print("invalid base_sary,it must be positive")
      performance_rate=int(input("Enter performance_rate "))

   bonus=calculate_bonus(base_salary,performance_rate)
   gross_salary=bonus+base_salary
   tax=calculate_tax(gross_salary)
   net_salary=gross_salary-tax

   print("\n" + "="*40)
   print(f"┌ PAYROLL STATEMENT FOR: {Name}")  
   print("="*40)
   print(f"· Base Salary:  {base_salary:.2f} EGP")  
   print(f"· Earned Bonus:  {bonus:.2f} EGP")  
   print(f"· Tax Deductions:  {tax:.2f} EGP")  
   print("="*40)
   print(f" NET PAYABLE CASH: {net_salary:.2f} EGP")  
   print("="*40)


main_hr_app()   