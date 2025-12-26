def accept_employee_information():

  employee_information = {}
  employee_information["name"] = input("Enter the employee's name: ")
  employee_information["designation"] = input("Enter the employee's designation: ")
  employee_information["salary"] = input("Enter the employee's salary: ")
  return employee_information


if __name__ == "__main__":
  employee_information = accept_employee_information()
  print(f"The employee information is: {employee_information}")

