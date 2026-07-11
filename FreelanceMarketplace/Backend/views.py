import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from db import (
    freelancers_col, clients_col, projects_col, bids_col, contracts_col,
    get_next_sequence, serialize_doc, serialize_list
)

# Helper function to load JSON request body
def get_json_body(request):
    try:
        return json.loads(request.body.decode('utf-8'))
    except Exception:
        return None

# ==========================================
# MODULE 1: FREELANCER MANAGEMENT
# ==========================================

@csrf_exempt
@require_http_methods(["POST"])
def freelancer_add(request):
    data = get_json_body(request)
    if data is None:
        return JsonResponse({"error": "Invalid JSON format"}, status=400)
    
    # Validation
    required_fields = ["full_name", "email", "phone", "skills", "experience", "hourly_rate"]
    for field in required_fields:
        if field not in data:
            return JsonResponse({"error": f"Missing required field: {field}"}, status=400)

    # Generate custom sequence id if not provided
    fid = data.get("freelancer_id")
    if fid is None:
        fid = get_next_sequence("freelancer_id", 101)
    else:
        try:
            fid = int(fid)
        except ValueError:
            return JsonResponse({"error": "freelancer_id must be a number"}, status=400)
        
        # Check if already exists
        if freelancers_col.find_one({"freelancer_id": fid}):
            return JsonResponse({"error": f"Freelancer with freelancer_id {fid} already exists"}, status=400)

    # Check for duplicate email
    if freelancers_col.find_one({"email": data["email"]}):
         return JsonResponse({"error": f"Freelancer with email {data['email']} already exists"}, status=400)

    freelancer = {
        "freelancer_id": fid,
        "full_name": str(data["full_name"]),
        "email": str(data["email"]),
        "phone": str(data["phone"]),
        "skills": str(data["skills"]),
        "experience": int(data["experience"]),
        "hourly_rate": float(data["hourly_rate"])
    }
    
    freelancers_col.insert_one(freelancer)
    return JsonResponse(serialize_doc(freelancer), status=201)

@csrf_exempt
@require_http_methods(["GET"])
def freelancers_list(request):
    freelancers = list(freelancers_col.find({}))
    return JsonResponse(serialize_list(freelancers), safe=False, status=200)

@csrf_exempt
@require_http_methods(["PUT"])
def freelancer_update(request, id):
    data = get_json_body(request)
    if data is None:
        return JsonResponse({"error": "Invalid JSON format"}, status=400)

    freelancer = freelancers_col.find_one({"freelancer_id": int(id)})
    if not freelancer:
        return JsonResponse({"error": "Freelancer not found"}, status=404)

    # Update allowed fields
    update_fields = {}
    if "full_name" in data: update_fields["full_name"] = str(data["full_name"])
    if "email" in data: update_fields["email"] = str(data["email"])
    if "phone" in data: update_fields["phone"] = str(data["phone"])
    if "skills" in data: update_fields["skills"] = str(data["skills"])
    if "experience" in data: update_fields["experience"] = int(data["experience"])
    if "hourly_rate" in data: update_fields["hourly_rate"] = float(data["hourly_rate"])

    if update_fields:
        freelancers_col.update_one({"freelancer_id": int(id)}, {"$set": update_fields})

    updated_freelancer = freelancers_col.find_one({"freelancer_id": int(id)})
    return JsonResponse(serialize_doc(updated_freelancer), status=200)

@csrf_exempt
@require_http_methods(["DELETE"])
def freelancer_delete(request, id):
    freelancer = freelancers_col.find_one({"freelancer_id": int(id)})
    if not freelancer:
        return JsonResponse({"error": "Freelancer not found"}, status=404)

    freelancers_col.delete_one({"freelancer_id": int(id)})
    return JsonResponse({"message": f"Freelancer with ID {id} deleted successfully"}, status=200)


# ==========================================
# MODULE 2: CLIENT MANAGEMENT
# ==========================================

@csrf_exempt
@require_http_methods(["POST"])
def client_add(request):
    data = get_json_body(request)
    if data is None:
        return JsonResponse({"error": "Invalid JSON format"}, status=400)
    
    required_fields = ["company_name", "contact_person", "email", "phone", "location"]
    for field in required_fields:
        if field not in data:
            return JsonResponse({"error": f"Missing required field: {field}"}, status=400)

    cid = data.get("client_id")
    if cid is None:
        cid = get_next_sequence("client_id", 201)
    else:
        try:
            cid = int(cid)
        except ValueError:
            return JsonResponse({"error": "client_id must be a number"}, status=400)
        
        if clients_col.find_one({"client_id": cid}):
            return JsonResponse({"error": f"Client with client_id {cid} already exists"}, status=400)

    if clients_col.find_one({"email": data["email"]}):
         return JsonResponse({"error": f"Client with email {data['email']} already exists"}, status=400)

    client_doc = {
        "client_id": cid,
        "company_name": str(data["company_name"]),
        "contact_person": str(data["contact_person"]),
        "email": str(data["email"]),
        "phone": str(data["phone"]),
        "location": str(data["location"])
    }
    
    clients_col.insert_one(client_doc)
    return JsonResponse(serialize_doc(client_doc), status=201)

@csrf_exempt
@require_http_methods(["GET"])
def clients_list(request):
    clients = list(clients_col.find({}))
    return JsonResponse(serialize_list(clients), safe=False, status=200)

@csrf_exempt
@require_http_methods(["PUT"])
def client_update(request, id):
    data = get_json_body(request)
    if data is None:
        return JsonResponse({"error": "Invalid JSON format"}, status=400)

    client_doc = clients_col.find_one({"client_id": int(id)})
    if not client_doc:
        return JsonResponse({"error": "Client not found"}, status=404)

    update_fields = {}
    if "company_name" in data: update_fields["company_name"] = str(data["company_name"])
    if "contact_person" in data: update_fields["contact_person"] = str(data["contact_person"])
    if "email" in data: update_fields["email"] = str(data["email"])
    if "phone" in data: update_fields["phone"] = str(data["phone"])
    if "location" in data: update_fields["location"] = str(data["location"])

    if update_fields:
        clients_col.update_one({"client_id": int(id)}, {"$set": update_fields})

    updated_client = clients_col.find_one({"client_id": int(id)})
    return JsonResponse(serialize_doc(updated_client), status=200)

@csrf_exempt
@require_http_methods(["DELETE"])
def client_delete(request, id):
    client_doc = clients_col.find_one({"client_id": int(id)})
    if not client_doc:
        return JsonResponse({"error": "Client not found"}, status=404)

    clients_col.delete_one({"client_id": int(id)})
    return JsonResponse({"message": f"Client with ID {id} deleted successfully"}, status=200)


# ==========================================
# MODULE 3: PROJECT MANAGEMENT
# ==========================================

@csrf_exempt
@require_http_methods(["POST"])
def project_add(request):
    data = get_json_body(request)
    if data is None:
        return JsonResponse({"error": "Invalid JSON format"}, status=400)
    
    required_fields = ["project_title", "description", "category", "budget", "deadline", "client_name"]
    for field in required_fields:
        if field not in data:
            return JsonResponse({"error": f"Missing required field: {field}"}, status=400)

    pid = data.get("project_id")
    if pid is None:
        pid = get_next_sequence("project_id", 301)
    else:
        try:
            pid = int(pid)
        except ValueError:
            return JsonResponse({"error": "project_id must be a number"}, status=400)
        
        if projects_col.find_one({"project_id": pid}):
            return JsonResponse({"error": f"Project with project_id {pid} already exists"}, status=400)

    project = {
        "project_id": pid,
        "project_title": str(data["project_title"]),
        "description": str(data["description"]),
        "category": str(data["category"]),
        "budget": float(data["budget"]),
        "deadline": str(data["deadline"]),  # Store as YYYY-MM-DD
        "client_name": str(data["client_name"])
    }
    
    projects_col.insert_one(project)
    return JsonResponse(serialize_doc(project), status=201)

@csrf_exempt
@require_http_methods(["GET"])
def projects_list(request):
    projects = list(projects_col.find({}))
    return JsonResponse(serialize_list(projects), safe=False, status=200)

@csrf_exempt
@require_http_methods(["PUT"])
def project_update(request, id):
    data = get_json_body(request)
    if data is None:
        return JsonResponse({"error": "Invalid JSON format"}, status=400)

    project = projects_col.find_one({"project_id": int(id)})
    if not project:
        return JsonResponse({"error": "Project not found"}, status=404)

    update_fields = {}
    if "project_title" in data: update_fields["project_title"] = str(data["project_title"])
    if "description" in data: update_fields["description"] = str(data["description"])
    if "category" in data: update_fields["category"] = str(data["category"])
    if "budget" in data: update_fields["budget"] = float(data["budget"])
    if "deadline" in data: update_fields["deadline"] = str(data["deadline"])
    if "client_name" in data: update_fields["client_name"] = str(data["client_name"])

    if update_fields:
        projects_col.update_one({"project_id": int(id)}, {"$set": update_fields})

    updated_project = projects_col.find_one({"project_id": int(id)})
    return JsonResponse(serialize_doc(updated_project), status=200)

@csrf_exempt
@require_http_methods(["DELETE"])
def project_delete(request, id):
    project = projects_col.find_one({"project_id": int(id)})
    if not project:
        return JsonResponse({"error": "Project not found"}, status=404)

    projects_col.delete_one({"project_id": int(id)})
    return JsonResponse({"message": f"Project with ID {id} deleted successfully"}, status=200)


# ==========================================
# MODULE 4: BID MANAGEMENT
# ==========================================

@csrf_exempt
@require_http_methods(["POST"])
def bid_add(request):
    data = get_json_body(request)
    if data is None:
        return JsonResponse({"error": "Invalid JSON format"}, status=400)
    
    required_fields = ["project_title", "freelancer_name", "bid_amount", "proposal"]
    for field in required_fields:
        if field not in data:
            return JsonResponse({"error": f"Missing required field: {field}"}, status=400)

    bid_id = data.get("bid_id")
    if bid_id is None:
        bid_id = get_next_sequence("bid_id", 401)
    else:
        try:
            bid_id = int(bid_id)
        except ValueError:
            return JsonResponse({"error": "bid_id must be a number"}, status=400)
        
        if bids_col.find_one({"bid_id": bid_id}):
            return JsonResponse({"error": f"Bid with bid_id {bid_id} already exists"}, status=400)

    bid = {
        "bid_id": bid_id,
        "project_title": str(data["project_title"]),
        "freelancer_name": str(data["freelancer_name"]),
        "bid_amount": float(data["bid_amount"]),
        "proposal": str(data["proposal"]),
        "status": str(data.get("status", "Pending"))  # Pending, Accepted, Rejected
    }
    
    bids_col.insert_one(bid)
    return JsonResponse(serialize_doc(bid), status=201)

@csrf_exempt
@require_http_methods(["GET"])
def bids_list(request):
    bids = list(bids_col.find({}))
    return JsonResponse(serialize_list(bids), safe=False, status=200)

@csrf_exempt
@require_http_methods(["PUT"])
def bid_update(request, id):
    data = get_json_body(request)
    if data is None:
        return JsonResponse({"error": "Invalid JSON format"}, status=400)

    bid = bids_col.find_one({"bid_id": int(id)})
    if not bid:
        return JsonResponse({"error": "Bid not found"}, status=404)

    update_fields = {}
    if "project_title" in data: update_fields["project_title"] = str(data["project_title"])
    if "freelancer_name" in data: update_fields["freelancer_name"] = str(data["freelancer_name"])
    if "bid_amount" in data: update_fields["bid_amount"] = float(data["bid_amount"])
    if "proposal" in data: update_fields["proposal"] = str(data["proposal"])
    if "status" in data: 
        status_val = str(data["status"])
        if status_val not in ["Pending", "Accepted", "Rejected"]:
            return JsonResponse({"error": "Status must be Pending, Accepted, or Rejected"}, status=400)
        update_fields["status"] = status_val

    if update_fields:
        bids_col.update_one({"bid_id": int(id)}, {"$set": update_fields})

    updated_bid = bids_col.find_one({"bid_id": int(id)})
    return JsonResponse(serialize_doc(updated_bid), status=200)

@csrf_exempt
@require_http_methods(["DELETE"])
def bid_delete(request, id):
    bid = bids_col.find_one({"bid_id": int(id)})
    if not bid:
        return JsonResponse({"error": "Bid not found"}, status=404)

    bids_col.delete_one({"bid_id": int(id)})
    return JsonResponse({"message": f"Bid with ID {id} deleted successfully"}, status=200)


# ==========================================
# MODULE 5: CONTRACT MANAGEMENT
# ==========================================

@csrf_exempt
@require_http_methods(["POST"])
def contract_add(request):
    data = get_json_body(request)
    if data is None:
        return JsonResponse({"error": "Invalid JSON format"}, status=400)
    
    required_fields = ["project_title", "freelancer_name", "client_name", "agreed_budget", "start_date", "end_date"]
    for field in required_fields:
        if field not in data:
            return JsonResponse({"error": f"Missing required field: {field}"}, status=400)

    contract_id = data.get("contract_id")
    if contract_id is None:
        contract_id = get_next_sequence("contract_id", 501)
    else:
        try:
            contract_id = int(contract_id)
        except ValueError:
            return JsonResponse({"error": "contract_id must be a number"}, status=400)
        
        if contracts_col.find_one({"contract_id": contract_id}):
            return JsonResponse({"error": f"Contract with contract_id {contract_id} already exists"}, status=400)

    contract = {
        "contract_id": contract_id,
        "project_title": str(data["project_title"]),
        "freelancer_name": str(data["freelancer_name"]),
        "client_name": str(data["client_name"]),
        "agreed_budget": float(data["agreed_budget"]),
        "start_date": str(data["start_date"]),
        "end_date": str(data["end_date"]),
        "contract_status": str(data.get("contract_status", "Active"))  # Active, Completed, Cancelled
    }
    
    contracts_col.insert_one(contract)
    return JsonResponse(serialize_doc(contract), status=201)

@csrf_exempt
@require_http_methods(["GET"])
def contracts_list(request):
    contracts = list(contracts_col.find({}))
    return JsonResponse(serialize_list(contracts), safe=False, status=200)

@csrf_exempt
@require_http_methods(["PUT"])
def contract_update(request, id):
    data = get_json_body(request)
    if data is None:
        return JsonResponse({"error": "Invalid JSON format"}, status=400)

    contract = contracts_col.find_one({"contract_id": int(id)})
    if not contract:
        return JsonResponse({"error": "Contract not found"}, status=404)

    update_fields = {}
    if "project_title" in data: update_fields["project_title"] = str(data["project_title"])
    if "freelancer_name" in data: update_fields["freelancer_name"] = str(data["freelancer_name"])
    if "client_name" in data: update_fields["client_name"] = str(data["client_name"])
    if "agreed_budget" in data: update_fields["agreed_budget"] = float(data["agreed_budget"])
    if "start_date" in data: update_fields["start_date"] = str(data["start_date"])
    if "end_date" in data: update_fields["end_date"] = str(data["end_date"])
    if "contract_status" in data:
        status_val = str(data["contract_status"])
        if status_val not in ["Active", "Completed", "Cancelled"]:
            return JsonResponse({"error": "Status must be Active, Completed, or Cancelled"}, status=400)
        update_fields["contract_status"] = status_val

    if update_fields:
        contracts_col.update_one({"contract_id": int(id)}, {"$set": update_fields})

    updated_contract = contracts_col.find_one({"contract_id": int(id)})
    return JsonResponse(serialize_doc(updated_contract), status=200)

@csrf_exempt
@require_http_methods(["DELETE"])
def contract_delete(request, id):
    contract = contracts_col.find_one({"contract_id": int(id)})
    if not contract:
        return JsonResponse({"error": "Contract not found"}, status=404)

    contracts_col.delete_one({"contract_id": int(id)})
    return JsonResponse({"message": f"Contract with ID {id} deleted successfully"}, status=200)
