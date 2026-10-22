# Colin Runion
# 10/22/2026
# Use a loop to calculate pay for ALL employees

# Create variables for the total values that display upon Done
total_employees = 0
total_overtime = 0
total_regular = 0
total_gross = 0

# request employee information

name = input("Enter employee's name or Done to terminate: ")

while name != "Done":
    
    total_employees += 1 # For every time this loop is ran, a new employee is added

    hoursWorked = float(input("How many hours did the employee work? "))

    payRate = float(input("What is this employee's pay rate? "))

    #evalute overtime

    if hoursWorked >40 :

        #calculate overtime
        overtimeHours = hoursWorked - 40
        #Calculate overPay
        overPay = overtimeHours * (payRate * 1.5)

        #calculate salary for reg hours

        regPay = 40 * payRate

        # calculate gross pay

        grossPay = regPay + overPay
    else:

        overPay = 0
        overtimeHours = 0

        regPay = hoursWorked * payRate
        grossPay = regPay
        
    # Add totals from all employees
    total_overtime += overPay
    total_regular += regPay
    total_gross += grossPay

    # Display output

    print("-------------------------------------")
    print("Employee name:  ",name,"\n")

    print(f'{"Hours Worked":<15}{"Pay Rate":<12}{"OverTime":<12}{"OverTime Pay":<20}{"RegHour Pay":<20}{"Gross Pay"}')
    print('--------------------------------------------------------------------------------------------------')
    print(f'{hoursWorked:<15}{payRate:<12}{overtimeHours:<12}{overPay:<20}{"$"}{regPay:<20.2f}{"$"}{grossPay:.2f}')
    
    # Ask the user for the next employee or Done
    name = input("Enter employee's name or Done to terminate: ")

# Loop breaks here. Display your totals below
print("Total number of employees entered: ", total_employees)
print("Total amount paid for overtime: $", format(total_overtime, ',.2f'))
print("Total amount paid for regular time: $", format(total_regular, ',.2f'))
print("Total amount paid in gross: $", format(total_gross, ',.2f'))