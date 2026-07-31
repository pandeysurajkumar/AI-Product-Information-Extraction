import re
from datetime import datetime
from typing import Dict, Any, Tuple

def parse_number(value_str: str) -> float:
    """Extract first numeric value from a string (e.g. '$19.99' -> 19.99, '500g' -> 500.0, '₹ 250' -> 250.0)."""
    if not value_str:
        return 0.0
    match = re.search(r"[-+]?\d*\.\d+|\d+", str(value_str).replace(",", ""))
    if match:
        try:
            return float(match.group(0))
        except ValueError:
            return 0.0
    return 0.0


def calculate_unit_price(mrp_val: str, quantity_val: str, weight_val: str) -> Dict[str, Any]:
    """Calculate price per unit or price per weight/volume unit."""
    mrp = parse_number(mrp_val)
    qty = parse_number(quantity_val) or 1.0
    weight = parse_number(weight_val)

    unit_price = round(mrp / qty, 2) if qty > 0 and mrp > 0 else 0.0
    
    # Calculate price per 100g/ml if weight is given
    price_per_100g = round((mrp / weight) * 100, 2) if weight > 0 and mrp > 0 else 0.0

    return {
        "unit_price": unit_price,
        "price_per_100g": price_per_100g,
        "mrp_numeric": mrp,
        "qty_numeric": qty,
        "weight_numeric": weight
    }


def parse_date(date_str: str) -> datetime:
    """Attempt to parse date strings in common formats (DD/MM/YYYY, YYYY-MM-DD, MM/YY, etc.)."""
    if not date_str or date_str.lower() in ["n/a", "none", "null", ""]:
        return None
    
    clean_str = date_str.strip()
    formats = [
        "%d/%m/%Y", "%d-%m-%Y", "%Y-%m-%d", "%Y/%m/%d",
        "%d/%m/%y", "%d-%m-%y", "%m/%Y", "%b %Y", "%B %Y", "%m/%y"
    ]
    for fmt in formats:
        try:
            return datetime.strptime(clean_str, fmt)
        except ValueError:
            continue
    return None


def calculate_shelf_life(mfg_date_str: str, expiry_date_str: str) -> Dict[str, Any]:
    """Calculate shelf life duration in days and remaining days from today."""
    mfg_dt = parse_date(mfg_date_str)
    exp_dt = parse_date(expiry_date_str)
    
    result = {
        "total_days": None,
        "days_remaining": None,
        "status": "Unknown",
        "status_color": "gray"
    }

    if mfg_dt and exp_dt and exp_dt > mfg_dt:
        result["total_days"] = (exp_dt - mfg_dt).days
    
    if exp_dt:
        today = datetime.now()
        rem_days = (exp_dt - today).days
        result["days_remaining"] = rem_days
        if rem_days < 0:
            result["status"] = "Expired"
            result["status_color"] = "#EF4444" # red
        elif rem_days <= 30:
            result["status"] = f"Expiring Soon ({rem_days} days left)"
            result["status_color"] = "#F59E0B" # amber
        else:
            result["status"] = f"Fresh ({rem_days} days remaining)"
            result["status_color"] = "#10B981" # green
            
    return result


def calculate_completion_stats(data: Dict[str, Any]) -> Dict[str, Any]:
    """Calculate how many fields were auto-extracted vs require manual input."""
    if not data:
        return {"total": 13, "ai_filled": 0, "manual": 13, "percentage": 0}

    fields = [
        "brand", "product_name", "product_type", "category", "weight",
        "quantity", "manufacturing_date", "expiry_date", "mrp",
        "batch_number", "manufacturer", "ingredients", "description"
    ]

    total = len(fields)
    ai_filled = sum(1 for f in fields if data.get(f) and str(data.get(f)).strip() != "")
    manual = total - ai_filled
    percentage = int(round((ai_filled / total) * 100))

    return {
        "total": total,
        "ai_filled": ai_filled,
        "manual": manual,
        "percentage": percentage
    }
