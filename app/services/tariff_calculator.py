def calculate_tariff(base_price, tariff_percent, shipping_cost=0.0, mpf=0.0):
    tariff = (tariff_percent / 100) * base_price
    landed_cost = base_price + tariff + shipping_cost + mpf
    return {
        "base_price": round(base_price, 2),
        "tariff_percent": round(tariff_percent, 2),
        "tariff_amount": round(tariff, 2),
        "shipping_cost": round(shipping_cost, 2),
        "mpf": round(mpf, 2),
        "landed_cost": round(landed_cost, 2)
    }