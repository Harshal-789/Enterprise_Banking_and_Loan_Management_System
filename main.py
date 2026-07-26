from fastapi import FastAPI

from api.customer_api import router as customer_router
from api.branch_api import router as branch_router

app = FastAPI(
    title="Enterprise Banking and Loan Management System API",
    version="1.0.0"
)

app.include_router(customer_router)
app.include_router(branch_router)

from services.customer_service import (
    register_customer,
    update_customer,
    search_customer,
    view_customer_profile,
    view_all_customers,
    deactivate_customer,
    activate_customer
)

from services.branch_service import (
    add_branch,
    search_branch,
    update_branch,
    activate_branch,
    deactivate_branch,
    view_all_branches
)

from services.account_service import (
    open_account,
    view_account_balance,
    freeze_account,
    activate_account,
    view_all_accounts
)

from services.transaction_service import (
    deposit_money,
    withdraw_money,
    view_transaction_history,
    view_last_n_transactions
)

from services.fund_transfer_service import (
    transfer_funds,
    view_transfer_history
)

from services.loan_service import (
    apply_loan,
    approve_loan,
    reject_loan,
    record_emi_payment,
    view_pending_amount,
    view_all_loans
)

from services.report_service import (
    daily_transaction_report,
    account_balance_report,
    active_loan_report,
    defaulter_report,
    branch_wise_deposit_report,
    customer_summary_report
)


def get_choice():
    try:
        return int(input("Enter Choice: "))
    except ValueError:
        print("Please enter a valid number.")
        return -1


def customer_menu():

    while True:

        print("\n========== CUSTOMER MANAGEMENT ==========")
        print("1. Register Customer")
        print("2. Update Customer")
        print("3. Search Customer")
        print("4. View Customer Profile")
        print("5. View All Customers")
        print("6. Deactivate Customer")
        print("7. Activate Customer")
        print("8. Back")

        choice = get_choice()

        if choice == 1:
            register_customer()

        elif choice == 2:
            update_customer()

        elif choice == 3:
            search_customer()

        elif choice == 4:
            view_customer_profile()

        elif choice == 5:
            view_all_customers()

        elif choice == 6:
            deactivate_customer()

        elif choice == 7:
            activate_customer()

        elif choice == 8:
            break

        else:
            print("Invalid Choice.")


def branch_menu():

    while True:

        print("\n========== BRANCH MANAGEMENT ==========")
        print("1. Add Branch")
        print("2. Search Branch")
        print("3. Update Branch")
        print("4. Activate Branch")
        print("5. Deactivate Branch")
        print("6. View All Branches")
        print("7. Back")

        choice = get_choice()

        if choice == 1:
            add_branch()

        elif choice == 2:
            search_branch()

        elif choice == 3:
            update_branch()

        elif choice == 4:
            activate_branch()

        elif choice == 5:
            deactivate_branch()

        elif choice == 6:
            view_all_branches()

        elif choice == 7:
            break

        else:
            print("Invalid Choice.")


def account_menu():

    while True:

        print("\n========== ACCOUNT MANAGEMENT ==========")
        print("1. Open Account")
        print("2. View Account Balance")
        print("3. Freeze Account")
        print("4. Activate Account")
        print("5. View All Accounts")
        print("6. Back")

        choice = get_choice()

        if choice == 1:
            open_account()

        elif choice == 2:
            view_account_balance()

        elif choice == 3:
            freeze_account()

        elif choice == 4:
            activate_account()

        elif choice == 5:
            view_all_accounts()

        elif choice == 6:
            break

        else:
            print("Invalid Choice.")


def transaction_menu():

    while True:

        print("\n========== TRANSACTION MANAGEMENT ==========")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. View Transaction History")
        print("4. View Last N Transactions")
        print("5. Back")

        choice = get_choice()

        if choice == 1:
            deposit_money()

        elif choice == 2:
            withdraw_money()

        elif choice == 3:
            view_transaction_history()

        elif choice == 4:
            view_last_n_transactions()

        elif choice == 5:
            break

        else:
            print("Invalid Choice.")


def fund_transfer_menu():

    while True:

        print("\n========== FUND TRANSFER ==========")
        print("1. Transfer Funds")
        print("2. View Transfer History")
        print("3. Back")

        choice = get_choice()

        if choice == 1:
            transfer_funds()

        elif choice == 2:
            view_transfer_history()

        elif choice == 3:
            break

        else:
            print("Invalid Choice.")


def loan_menu():

    while True:

        print("\n========== LOAN MANAGEMENT ==========")
        print("1. Apply Loan")
        print("2. Approve Loan")
        print("3. Reject Loan")
        print("4. Record EMI Payment")
        print("5. View Pending Amount")
        print("6. View All Loans")
        print("7. Back")

        choice = get_choice()

        if choice == 1:
            apply_loan()

        elif choice == 2:
            approve_loan()

        elif choice == 3:
            reject_loan()

        elif choice == 4:
            record_emi_payment()

        elif choice == 5:
            view_pending_amount()

        elif choice == 6:
            view_all_loans()

        elif choice == 7:
            break

        else:
            print("Invalid Choice.")


def report_menu():

    while True:

        print("\n========== REPORTS ==========")
        print("1. Daily Transaction Report")
        print("2. Account Balance Report")
        print("3. Active Loan Report")
        print("4. Defaulter Report")
        print("5. Branch Wise Deposit Report")
        print("6. Customer Summary Report")
        print("7. Back")

        choice = get_choice()

        if choice == 1:
            daily_transaction_report()

        elif choice == 2:
            account_balance_report()

        elif choice == 3:
            active_loan_report()

        elif choice == 4:
            defaulter_report()

        elif choice == 5:
            branch_wise_deposit_report()

        elif choice == 6:
            customer_summary_report()

        elif choice == 7:
            break

        else:
            print("Invalid Choice.")


def main():

    while True:

        print("\n==============================================")
        print(" ENTERPRISE BANKING AND LOAN MANAGEMENT SYSTEM ")
        print("==============================================")
        print("1. Customer Management")
        print("2. Branch Management")
        print("3. Account Management")
        print("4. Transaction Management")
        print("5. Fund Transfer")
        print("6. Loan Management")
        print("7. Reports")
        print("8. Exit")

        choice = get_choice()

        if choice == 1:
            customer_menu()

        elif choice == 2:
            branch_menu()

        elif choice == 3:
            account_menu()

        elif choice == 4:
            transaction_menu()

        elif choice == 5:
            fund_transfer_menu()

        elif choice == 6:
            loan_menu()

        elif choice == 7:
            report_menu()

        elif choice == 8:
            print("\nThank You for Using Enterprise Banking and Loan Management System.")
            break

        else:
            print("Invalid Choice.")


if __name__ == "__main__":
    main()