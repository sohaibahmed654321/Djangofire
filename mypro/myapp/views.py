from django.shortcuts import render, redirect
from .firebase import db  # your firebase config file

def home_view(request):
    msg = ""
    if request.method == "POST":
        # Ye sirf add ke liye hoga
        name = request.POST.get("name")
        email = request.POST.get("email")
        age = int(request.POST.get("age")) if request.POST.get("age") else None
        gender = request.POST.get("gender")

        data = {
            "name": name,
            "email": email,
            "age": age,
            "gender": gender
        }

        db.collection("test1").add(data)
        return redirect('/?msg=added')

    # Messages for operations
    msg_key = request.GET.get("msg")
    if msg_key == "added":
        msg = "Data Inserted Successfully!"
    elif msg_key == "updated":
        msg = "Data Updated Successfully!"
    elif msg_key == "deleted":
        msg = "Data Deleted Successfully!"

    # Fetch all records for display
    docs = db.collection("test1").stream()
    records = []
    for doc in docs:
        d = doc.to_dict()
        d["id"] = doc.id
        records.append(d)

    return render(request, "home.html", {"records": records, "msg": msg})


def edit_view(request, doc_id):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        age = int(request.POST.get("age")) if request.POST.get("age") else None
        gender = request.POST.get("gender")

        data = {
            "name": name,
            "email": email,
            "age": age,
            "gender": gender
        }

        db.collection("test1").document(doc_id).update(data)
        return redirect('/?msg=updated')

    # GET request: load form
    doc = db.collection("test1").document(doc_id).get()
    if not doc.exists:
        return redirect('/')

    data = doc.to_dict()
    data["id"] = doc_id

    docs = db.collection("test1").stream()
    records = []
    for d in docs:
        obj = d.to_dict()
        obj["id"] = d.id
        records.append(obj)

    return render(request, "home.html", {"data": data, "records": records})


def delete_view(request, doc_id):
    db.collection("test1").document(doc_id).delete()
    return redirect('/?msg=deleted')
