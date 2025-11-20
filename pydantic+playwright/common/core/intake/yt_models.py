import yt.wrapper


@yt.wrapper.yt_dataclass
class ApprovedOrdersMarket:
    clid: int | None
    vid: str | None
    promocode: str | None
    date: str | None
    is_first_order: bool | None
    partner_payment_no_vat: float | None


@yt.wrapper.yt_dataclass
class CreatedOrdersMarket:
    clid: int | None
    vid: str | None
    promocode: str | None
    date: str | None
    is_first_order: bool | None
    partner_payment_no_vat_max: float | None


@yt.wrapper.yt_dataclass
class OrdersByCategories:
    clid: int | None
    vid: str | None
    promocode: str | None
    date: str | None
    category_id: int | None
    partner_payment_no_vat_max: float | None


@yt.wrapper.yt_dataclass
class ApprovedHotelOrdersTravel:
    clid: str | None
    date: str | None
    vid: str | None
    country: str | None
    confirmed_orders_hotel: int | None
    confirmed_fee_amount_hotel: float | None
    confirmed_order_amount_hotel: float | None


@yt.wrapper.yt_dataclass
class ApprovedTrainOrdersTravel:
    clid: str | None
    date: str | None
    vid: str | None
    country: str | None
    confirmed_orders_train: int | None
    confirmed_fee_amount_train: float | None
    confirmed_order_amount_train: float | None


@yt.wrapper.yt_dataclass
class ApprovedAviaOrdersTravel:
    clid: str | None
    date: str | None
    vid: str | None
    country: str | None
    confirmed_orders_avia: int | None
    confirmed_fee_amount_avia: float | None
    confirmed_order_amount_avia: float | None


@yt.wrapper.yt_dataclass
class MarketVisits:
    pass


@yt.wrapper.yt_dataclass
class TravelVisits:
    pass


@yt.wrapper.yt_dataclass
class TravelDetails:
    clid: str | None
    category: str | None
    booking_partner_id: str | None
    booking_partner_name: str | None
    created_at: str | None
    updated_at: str | None
    country_type: str | None
    hotel_city: str | None
    vid: str | None
    state: str | None
    commission: float | None
    fee_amount: float | None
    check_in: str | None
    check_out: str | None
    promo_code: str | None
    source_platform: str | None
    cancellation_reason: str | None
