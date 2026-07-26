from database import SessionLocal
from models.branch_model import Branch

from utilities.logger_config import (
    application_logger,
    exception_logger
)


def add_branch():

    session = None

    try:

        session = SessionLocal()

        branch_name = input("Enter Branch Name: ")
        branch_code = input("Enter Branch Code: ")
        city = input("Enter City: ")
        state = input("Enter State: ")
        manager_name = input("Enter Manager Name: ")

        branch = Branch(
            branch_name=branch_name,
            branch_code=branch_code,
            city=city,
            state=state,
            manager_name=manager_name,
            branch_status="Active"
        )

        session.add(branch)
        session.commit()

        application_logger.info(
            f"Branch Created Successfully : {branch.branch_id}"
        )

        print("\nBranch Added Successfully.")
        print("Branch ID :", branch.branch_id)

    except Exception as e:

        if session:
            session.rollback()

        exception_logger.exception(str(e))
        print("Error :", e)

    finally:

        if session:
            session.close()


def search_branch():

    session = None

    try:

        session = SessionLocal()

        branch_id = int(input("Enter Branch ID : "))

        branch = session.query(Branch).filter(
            Branch.branch_id == branch_id
        ).first()

        if branch is None:
            print("Branch not found.")
            return

        print("\nBranch Details")
        print("-" * 40)
        print("Branch ID :", branch.branch_id)
        print("Branch Name :", branch.branch_name)
        print("Branch Code :", branch.branch_code)
        print("City :", branch.city)
        print("State :", branch.state)
        print("Manager :", branch.manager_name)
        print("Status :", branch.branch_status)

    except Exception as e:

        exception_logger.exception(str(e))
        print("Error :", e)

    finally:

        if session:
            session.close()


def update_branch():

    session = None

    try:

        session = SessionLocal()

        branch_id = int(input("Enter Branch ID : "))

        branch = session.query(Branch).filter(
            Branch.branch_id == branch_id
        ).first()

        if branch is None:
            print("Branch not found.")
            return

        print("\nLeave blank to keep existing value.\n")

        branch_name = input(f"Branch Name ({branch.branch_name}) : ")
        city = input(f"City ({branch.city}) : ")
        state = input(f"State ({branch.state}) : ")
        manager = input(f"Manager ({branch.manager_name}) : ")

        if branch_name:
            branch.branch_name = branch_name

        if city:
            branch.city = city

        if state:
            branch.state = state

        if manager:
            branch.manager_name = manager

        session.commit()

        application_logger.info(
            f"Branch Updated : {branch.branch_id}"
        )

        print("Branch Updated Successfully.")

    except Exception as e:

        if session:
            session.rollback()

        exception_logger.exception(str(e))
        print("Error :", e)

    finally:

        if session:
            session.close()


def deactivate_branch():

    session = None

    try:

        session = SessionLocal()

        branch_id = int(input("Enter Branch ID : "))

        branch = session.query(Branch).filter(
            Branch.branch_id == branch_id
        ).first()

        if branch is None:
            print("Branch not found.")
            return

        branch.branch_status = "Inactive"

        session.commit()

        application_logger.info(
            f"Branch Deactivated : {branch.branch_id}"
        )

        print("Branch Deactivated Successfully.")

    except Exception as e:

        if session:
            session.rollback()

        exception_logger.exception(str(e))
        print("Error :", e)

    finally:

        if session:
            session.close()


def activate_branch():

    session = None

    try:

        session = SessionLocal()

        branch_id = int(input("Enter Branch ID : "))

        branch = session.query(Branch).filter(
            Branch.branch_id == branch_id
        ).first()

        if branch is None:
            print("Branch not found.")
            return

        branch.branch_status = "Active"

        session.commit()

        application_logger.info(
            f"Branch Activated : {branch.branch_id}"
        )

        print("Branch Activated Successfully.")

    except Exception as e:

        if session:
            session.rollback()

        exception_logger.exception(str(e))
        print("Error :", e)

    finally:

        if session:
            session.close()


def view_all_branches():

    session = None

    try:

        session = SessionLocal()

        branches = session.query(Branch).all()

        if not branches:
            print("No Branches Found.")
            return

        print("\nBranch List")
        print("=" * 70)

        for branch in branches:

            print({
                "Branch ID": branch.branch_id,
                "Branch Name": branch.branch_name,
                "Branch Code": branch.branch_code,
                "City": branch.city,
                "State": branch.state,
                "Manager": branch.manager_name,
                "Status": branch.branch_status
            })

        application_logger.info("Viewed All Branches.")

    except Exception as e:

        exception_logger.exception(str(e))
        print("Error :", e)

    finally:

        if session:
            session.close()