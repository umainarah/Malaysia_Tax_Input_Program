from functions import (
    calculate_chargeable_income,
    calculate_tax_before_rebate,
    calculate_tax_rebate,
    calculate_final_tax,
    register_user,
    login_user,
    save_tax_record,
    view_tax_records
)


def get_non_negative_amount(prompt):
    while True:
        try:
            amount = float(input(prompt))
            if amount < 0:
                print("Amount cannot be negative. Please try again.")
            else:
                return amount
        except ValueError:
            print("Invalid input. Please enter a number.")


def tax_calculation(user_id):
    test_case_id = input("Enter Test Case ID (T01-T05 or Individual): ").strip()

    annual_income = get_non_negative_amount("Enter your annual income (RM): ")

    while True:
        total_tax_relief = get_non_negative_amount("Enter your total tax relief (RM): ")
        if total_tax_relief > annual_income:
            print("Tax relief cannot be greater than annual income.")
        else:
            break

    chargeable_income = calculate_chargeable_income(
        annual_income, total_tax_relief
    )

    tax_before_rebate = calculate_tax_before_rebate(chargeable_income)

    tax_rebate = calculate_tax_rebate(
        chargeable_income, tax_before_rebate
    )

    final_tax = calculate_final_tax(
        tax_before_rebate, tax_rebate
    )

    print("\n========== MALAYSIAN TAX CALCULATION ==========")
    print(f"Annual Income: RM {annual_income:.2f}")
    print(f"Total Tax Relief: RM {total_tax_relief:.2f}")
    print(f"Chargeable Income: RM {chargeable_income:.2f}")
    print(f"Tax Before Rebate: RM {tax_before_rebate:.2f}")
    print(f"Individual Tax Rebate: RM {tax_rebate:.2f}")
    print(f"Final Tax Payable: RM {final_tax:.2f}")
    print("=============================================")

    save_tax_record(
        user_id,
        annual_income,
        total_tax_relief,
        chargeable_income,
        tax_before_rebate,
        tax_rebate,
        final_tax,
        test_case_id
    )


def main():
    while True:
        print("\n===== MALAYSIAN TAX INPUT PROGRAM =====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            register_user()

        elif choice == "2":
            logged_in_user = login_user()

            if logged_in_user:
                print(f"Welcome, {logged_in_user}!")

                while True:
                    print("\n===== USER MENU =====")
                    print("1. Calculate Tax")
                    print("2. View Previous Tax Records")
                    print("3. Logout")

                    user_choice = input("Enter your choice: ").strip()

                    if user_choice == "1":
                        tax_calculation(logged_in_user)

                    elif user_choice == "2":
                        view_tax_records(logged_in_user)

                    elif user_choice == "3":
                        print("You have logged out.")
                        break

                    else:
                        print("Invalid choice. Please try again.")

        elif choice == "3":
            print("Thank you for using the program.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()