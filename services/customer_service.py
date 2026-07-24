from datetime import datetime

from database import SessionLocal
from models.customer_model import Customer

from validations.validation import (
    validate_email,
    validate_phone,
    validate_pan,
    validate_aadhaar
)

from exceptions.custom_exception import (
    CustomerNotFoundException
)

from utilities.logger_config import (
    application_logger,
    exception_logger
)



# Register Customer


def register_customer():

    session = None

    try:

        session = SessionLocal()

        first_name = input("Enter First Name: ")
        last_name = input("Enter Last Name: ")
        email = input("Enter Email: ")
        phone = input("Enter Phone Number: ")
        address = input("Enter Address: ")
        aadhaar = input("Enter Aadhaar Number: ")
        pan = input("Enter PAN Number: ")
        dob = input("Enter Date of Birth (YYYY-MM-DD): ")

        validate_email(email)
        validate_phone(phone)
        validate_pan(pan)
        validate_aadhaar(aadhaar)

        customer = Customer(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone,
            address=address,
            aadhaar_number=aadhaar,
            pan_number=pan,
            date_of_birth=datetime.strptime(dob, "%Y-%m-%d").date(),
            kyc_status="Pending",
            customer_status="Active"
        )

        session.add(customer)
        session.commit()

        application_logger.info(
            f"Customer Registered Successfully. Customer ID: {customer.customer_id}"
        )

        print("\nCustomer Registered Successfully!")
        print(f"Customer ID: {customer.customer_id}")

    except Exception as e:

        if session:
            session.rollback()

        exception_logger.exception(str(e))
        print("Error:", e)

    finally:

        if session:
            session.close()



# Update Customer


def update_customer():

    session = None

    try:

        session = SessionLocal()

        customer_id = int(input("Enter Customer ID: "))

        customer = session.query(Customer).filter(
            Customer.customer_id == customer_id
        ).first()

        if customer is None:
            raise CustomerNotFoundException("Customer not found.")

        print("\nLeave the field blank if you don't want to update it.\n")

        first_name = input(f"First Name ({customer.first_name}): ")
        last_name = input(f"Last Name ({customer.last_name}): ")
        email = input(f"Email ({customer.email}): ")
        phone = input(f"Phone ({customer.phone}): ")
        address = input(f"Address ({customer.address}): ")

        if first_name:
            customer.first_name = first_name

        if last_name:
            customer.last_name = last_name

        if email:
            validate_email(email)
            customer.email = email

        if phone:
            validate_phone(phone)
            customer.phone = phone

        if address:
            customer.address = address

        session.commit()

        application_logger.info(
            f"Customer Updated Successfully. Customer ID: {customer.customer_id}"
        )

        print("Customer Updated Successfully.")

    except Exception as e:

        if session:
            session.rollback()

        exception_logger.exception(str(e))
        print("Error:", e)

    finally:

        if session:
            session.close()


# Search Customer


def search_customer():

    session = None

    try:

        session = SessionLocal()

        customer_id = int(input("Enter Customer ID: "))

        customer = session.query(Customer).filter(
            Customer.customer_id == customer_id
        ).first()

        if customer is None:
            raise CustomerNotFoundException("Customer not found.")

        print("\nCustomer Details")
        print("-" * 50)
        print(f"Customer ID      : {customer.customer_id}")
        print(f"First Name       : {customer.first_name}")
        print(f"Last Name        : {customer.last_name}")
        print(f"Email            : {customer.email}")
        print(f"Phone            : {customer.phone}")
        print(f"Address          : {customer.address}")
        print(f"Aadhaar Number   : {customer.aadhaar_number}")
        print(f"PAN Number       : {customer.pan_number}")
        print(f"Date of Birth    : {customer.date_of_birth}")
        print(f"KYC Status       : {customer.kyc_status}")
        print(f"Customer Status  : {customer.customer_status}")

    except Exception as e:

        exception_logger.exception(str(e))
        print("Error:", e)

    finally:

        if session:
            session.close()


# View Customer Profile

def view_customer_profile():

    search_customer()


# View All Customers

def view_all_customers():

    session = None

    try:

        session = SessionLocal()

        customers = session.query(Customer).all()

        if not customers:
            print("No Customers Found.")
            return

        print("\nCustomer List")
        print("=" * 120)

        for customer in customers:

            print({
                "Customer ID": customer.customer_id,
                "First Name": customer.first_name,
                "Last Name": customer.last_name,
                "Email": customer.email,
                "Phone": customer.phone,
                "Address": customer.address,
                "Aadhaar": customer.aadhaar_number,
                "PAN": customer.pan_number,
                "Date of Birth": str(customer.date_of_birth),
                "KYC Status": customer.kyc_status,
                "Customer Status": customer.customer_status
            })

        application_logger.info("Viewed All Customers.")

    except Exception as e:

        exception_logger.exception(str(e))
        print("Error:", e)

    finally:

        if session:
            session.close()


# Deactivate Customer

def deactivate_customer():

    session = None

    try:

        session = SessionLocal()

        customer_id = int(input("Enter Customer ID: "))

        customer = session.query(Customer).filter(
            Customer.customer_id == customer_id
        ).first()

        if customer is None:
            raise CustomerNotFoundException("Customer not found.")

        customer.customer_status = "Inactive"

        session.commit()

        application_logger.info(
            f"Customer Deactivated. Customer ID: {customer.customer_id}"
        )

        print("Customer Deactivated Successfully.")

    except Exception as e:

        if session:
            session.rollback()

        exception_logger.exception(str(e))
        print("Error:", e)

    finally:

        if session:
            session.close()


# Activate Customer

def activate_customer():

    session = None

    try:

        session = SessionLocal()

        customer_id = int(input("Enter Customer ID: "))

        customer = session.query(Customer).filter(
            Customer.customer_id == customer_id
        ).first()

        if customer is None:
            raise CustomerNotFoundException("Customer not found.")

        customer.customer_status = "Active"

        session.commit()

        application_logger.info(
            f"Customer Activated. Customer ID: {customer.customer_id}"
        )

        print("Customer Activated Successfully.")

    except Exception as e:

        if session:
            session.rollback()

        exception_logger.exception(str(e))
        print("Error:", e)

    finally:

        if session:
            session.close()