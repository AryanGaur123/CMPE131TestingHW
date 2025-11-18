import pytest
from src.order_io import load_order, write_receipt
from src.pricing import bulk_total

@pytest.fixture
def sample_order_csv(tmp_path):
    csv_path = tmp_path / "order.csv"
    csv_path.write_text("name,price\nApple,1.00\nBanana,2.50\n")
    return csv_path

def test_order_integration(tmp_path, sample_order_csv):
    # Load items from CSV
    items = load_order(sample_order_csv)
    prices = [item[1] for item in items]
    discount = 10
    tax = 0.1
    total = bulk_total(prices, discount, tax)
    # Write receipt
    receipt_path = tmp_path / "receipt.txt"
    write_receipt(receipt_path, items, discount, tax)
    # Check receipt contents
    content = receipt_path.read_text()
    assert "Apple" in content
    assert "Banana" in content
    assert "TOTAL:" in content
    # Check total value matches
    import re
    match = re.search(r"TOTAL:\s*\$([\d,.]+)", content)
    assert match
    receipt_total = float(match.group(1).replace(",", ""))
    assert pytest.approx(receipt_total, 0.01) == total
