from decimal import Decimal

from x10.perpetual.positions import PositionSide
from x10.utils.model import X10BaseModel


class FundingPaymentModel(X10BaseModel):
    id: int
    account_id: int
    market: str
    position_id: int
    side: PositionSide
    size: Decimal
    value: Decimal
    mark_price: Decimal
    funding_fee: Decimal
    funding_rate: Decimal
    paid_time: int
