def assign_technician(request: dict, technician: dict) -> tuple[bool, str]:
    """
    Призначає майстра на нову заявку, якщо майстер активний
    і його формат обслуговування відповідає формату заявки.
    """
    if request.get("status") != "new" or request.get("technician_id") is not None:
        return False, "Заявка не є новою або вже має призначеного майстра."

    if not technician.get("active"):
        return False, "Майстер неактивний."

    req_mode = request.get("mode")
    tech_mode = technician.get("mode")

    if tech_mode != "both" and tech_mode != req_mode:
        return False, f"Формат майстра ({tech_mode}) не відповідає формату заявки ({req_mode})."

    request["technician_id"] = technician["id"]
    request["status"] = "in_progress"
    return True, "Майстра успішно призначено."

if __name__ == "__main__":
    test_cases = [
        (
            "AC-01",
            {"status": "new", "technician_id": None, "mode": "remote"},
            {"id": 101, "active": True, "mode": "remote"},
        ),
        (
            "AC-02",
            {"status": "new", "technician_id": None, "mode": "onsite"},
            {"id": 102, "active": True, "mode": "both"},
        ),
        (
            "AC-03",
            {"status": "new", "technician_id": None, "mode": "onsite"},
            {"id": 103, "active": True, "mode": "remote"},
        ),
        (
            "AC-04",
            {"status": "new", "technician_id": None, "mode": "onsite"},
            {"id": 104, "active": False, "mode": "both"},
        ),
    ]

    for ac_id, req, tech in test_cases:
        ok, message = assign_technician(req, tech)
        print(f"{ac_id}: ok={ok} | msg='{message}' | request={req}")
