from db import freelancers_col, clients_col, projects_col, bids_col, contracts_col, counters_col

def seed():
    # 1. Seed Freelancer
    freelancer_data = {
        "freelancer_id": 101,
        "full_name": "Rahul Sharma",
        "email": "rahul@gmail.com",
        "phone": "9876543210",
        "skills": "MERN Stack, Django",
        "experience": 3,
        "hourly_rate": 20
    }
    if freelancers_col.find_one({"freelancer_id": 101}) is None:
        freelancers_col.insert_one(freelancer_data)
        print("Freelancer seeded.")
    else:
        print("Freelancer already exists, skipping.")

    # 2. Seed Client
    client_data = {
        "client_id": 201,
        "company_name": "Tech Solutions Pvt Ltd",
        "contact_person": "Anjali Verma",
        "email": "client@techsolutions.com",
        "phone": "9988776655",
        "location": "Bangalore"
    }
    if clients_col.find_one({"client_id": 201}) is None:
        clients_col.insert_one(client_data)
        print("Client seeded.")
    else:
        print("Client already exists, skipping.")

    # 3. Seed Project
    project_data = {
        "project_id": 301,
        "project_title": "E-Commerce Website",
        "description": "Develop a responsive e-commerce platform.",
        "category": "Web Development",
        "budget": 50000,
        "deadline": "2026-08-30",
        "client_name": "Tech Solutions Pvt Ltd"
    }
    if projects_col.find_one({"project_id": 301}) is None:
        projects_col.insert_one(project_data)
        print("Project seeded.")
    else:
        print("Project already exists, skipping.")

    # 4. Seed Bid
    bid_data = {
        "bid_id": 401,
        "project_title": "E-Commerce Website",
        "freelancer_name": "Rahul Sharma",
        "bid_amount": 45000,
        "proposal": "I can complete the project in 25 days.",
        "status": "Pending"
    }
    if bids_col.find_one({"bid_id": 401}) is None:
        bids_col.insert_one(bid_data)
        print("Bid seeded.")
    else:
        print("Bid already exists, skipping.")

    # 5. Seed Contract
    contract_data = {
        "contract_id": 501,
        "project_title": "E-Commerce Website",
        "freelancer_name": "Rahul Sharma",
        "client_name": "Tech Solutions Pvt Ltd",
        "agreed_budget": 45000,
        "start_date": "2026-08-05",
        "end_date": "2026-08-30",
        "contract_status": "Active"
    }
    if contracts_col.find_one({"contract_id": 501}) is None:
        contracts_col.insert_one(contract_data)
        print("Contract seeded.")
    else:
        print("Contract already exists, skipping.")

    # Initialize counters if not set
    counters = [
        {"_id": "freelancer_id", "seq": 101},
        {"_id": "client_id", "seq": 201},
        {"_id": "project_id", "seq": 301},
        {"_id": "bid_id", "seq": 401},
        {"_id": "contract_id", "seq": 501}
    ]
    for c in counters:
        if counters_col.find_one({"_id": c["_id"]}) is None:
            counters_col.insert_one(c)
            print(f"Counter {c['_id']} initialized.")

if __name__ == "__main__":
    print("Seeding database...")
    seed()
    print("Database seeding completed.")
