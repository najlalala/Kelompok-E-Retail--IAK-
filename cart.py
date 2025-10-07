# cart.py
from flask import Blueprint, request, jsonify, session

cart_bp = Blueprint("cart", __name__)

# ------------ helpers ------------
def _get_all():
    return session.setdefault("cart", [])

def _save_all(cart):
    session["cart"] = cart
    session.modified = True

def _normalize_supplier(v):
    try:
        return int(v)
    except Exception:
        return None

def _filter_by_supplier(items, supplier):
    sup = _normalize_supplier(supplier)
    if sup is None:
        return items
    return [it for it in items if _normalize_supplier(it.get("supplier")) == sup]

# ------------ endpoints ------------
@cart_bp.get("/")
def cart_view():
    # NEW: bisa filter per supplier ?supplier=1|2
    supplier = request.args.get("supplier")
    items_all = _get_all()
    items = _filter_by_supplier(items_all, supplier)
    total = sum((int(it.get("harga") or 0)) * (int(it.get("qty") or 0)) for it in items)
    return jsonify({"items": items, "total": total})

@cart_bp.post("/add")
def cart_add():
    data = request.get_json(silent=True) or {}
    if not data.get("id_product"):
        return jsonify({"error": "id_product wajib"}), 400

    # NEW: tag supplier pada item
    supplier = _normalize_supplier(data.get("supplier"))

    cart = _get_all()
    # kalau item sama + supplier sama → gabung qty
    for it in cart:
        if str(it.get("id_product")) == str(data["id_product"]) and _normalize_supplier(it.get("supplier")) == supplier:
            it["qty"] = int(it.get("qty", 0)) + int(data.get("qty", 1))
            _save_all(cart)
            return jsonify({"message": "updated"}), 200

    cart.append({
        "id_product": data["id_product"],
        "nama_product": data.get("nama_product"),
        "harga": int(data.get("harga") or 0),
        "stok": int(data.get("stok") or 0),
        "qty": int(data.get("qty") or 1),
        "supplier": supplier,  # NEW
    })
    _save_all(cart)
    return jsonify({"message": "added"}), 200

@cart_bp.post("/bulk_add")
def cart_bulk_add():
    data = request.get_json(silent=True) or {}
    items = data.get("items", [])
    # NEW: bisa kirim supplier di body (fallback ke per-item kalau ada)
    default_supplier = _normalize_supplier(data.get("supplier"))

    cart = _get_all()
    for new_item in items:
        supplier = _normalize_supplier(new_item.get("supplier"))
        if supplier is None:
            supplier = default_supplier
        found = False
        for it in cart:
            if str(it.get("id_product")) == str(new_item.get("id_product")) and _normalize_supplier(it.get("supplier")) == supplier:
                it["qty"] = int(it.get("qty", 0)) + int(new_item.get("qty", 1))
                found = True
                break
        if not found:
            cart.append({
                "id_product": new_item.get("id_product"),
                "nama_product": new_item.get("nama_product"),
                "harga": int(new_item.get("harga") or 0),
                "stok": int(new_item.get("stok") or 0),
                "qty": int(new_item.get("qty") or 1),
                "supplier": supplier,  # NEW
            })
    _save_all(cart)
    return jsonify({"message": "bulk added"}), 200

@cart_bp.post("/update")
def cart_update():
    data = request.get_json(silent=True) or {}
    id_product = data.get("id_product")
    qty = int(data.get("qty", 0))
    supplier = _normalize_supplier(data.get("supplier"))  # NEW: optional

    cart = _get_all()
    for it in cart:
        if str(it.get("id_product")) == str(id_product):
            # NEW: kalau ada supplier di body, pastikan cocok
            if supplier is not None and _normalize_supplier(it.get("supplier")) != supplier:
                continue
            if qty <= 0:
                cart.remove(it)
            else:
                it["qty"] = qty
            break
    _save_all(cart)
    return jsonify({"message": "updated"}), 200

@cart_bp.post("/clear")
def cart_clear():
    # NEW: bisa clear khusus supplier via body {"supplier": 1}
    data = request.get_json(silent=True) or {}
    supplier = _normalize_supplier(data.get("supplier"))
    cart = _get_all()
    if supplier is None:
        _save_all([])
    else:
        new_cart = [it for it in cart if _normalize_supplier(it.get("supplier")) != supplier]
        _save_all(new_cart)
    return jsonify({"message": "cleared"}), 200
