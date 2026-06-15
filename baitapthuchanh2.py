import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

DRINK_MENU = {
    "P1": {
        "name": "Phin Sữa Đá",
        "price": 35000
    },
    "F1": {
        "name": "Freeze Trà Xanh",
        "price": 55000
    },
    "T1": {
        "name": "Trà Sen Vàng",
        "price": 45000
    }
}


class ItemNotFoundError(Exception):
    """Lỗi không tìm thấy sản phẩm."""
    pass


class InvalidQuantityError(Exception):
    """Lỗi số lượng không hợp lệ."""
    pass


def add_to_order(current_order, drink_code, quantity):
    """Thêm món vào giỏ hàng."""

    drink_code = drink_code.strip().upper()

    if drink_code not in DRINK_MENU:
        raise ItemNotFoundError

    if quantity <= 0:
        raise InvalidQuantityError

    current_order.append(
        {
            "code": drink_code,
            "quantity": quantity
        }
    )

    logging.info(
        f"Added {quantity} of {drink_code} to order"
    )


def calculate_total(current_order):
    """Tính tổng tiền."""

    total = 0

    for item in current_order:

        price = DRINK_MENU[item["code"]]["price"]

        total += price * item["quantity"]

    return total