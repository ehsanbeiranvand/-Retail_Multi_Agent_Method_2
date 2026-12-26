import pytest

from agents.sales_agent import sales_agent


@pytest.mark.parametrize(
    "message",
    [
        "قیمت محصولات را بده",
        "قیمت محصولات و گزارش موجودی انبار را بده",
    ],
)
def test_sales_agent_product_prices(message):

    response = sales_agent(message)

    assert "محصولات موجود فروشگاه" in response
    assert "شامپو موهای خشک" in response
    assert "کرم مرطوب کننده" in response
    assert "250,000" in response
    assert "180,000" in response
    assert "شامپو بدن" not in response
    assert "متأسفانه" not in response