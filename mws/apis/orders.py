"""Amazon Orders API."""

from mws import MWS
from mws.decorators import next_token_action

# DEPRECATIONS
from mws.utils.deprecation import kwargs_renamed_for_v11
from mws.utils.params import enumerate_param, enumerate_params


class Orders(MWS):
    """Amazon Orders API

    Docs:
    https://docs.developer.amazonservices.com/en_US/orders-2013-09-01/Orders_Overview.html
    """

    URI = "/Orders/2013-09-01"
    VERSION = "2013-09-01"
    NAMESPACE = "{https://mws.amazonservices.com/Orders/2013-09-01}"
    NEXT_TOKEN_OPERATIONS = [
        "ListOrders",
        "ListOrderItems",
    ]

    @kwargs_renamed_for_v11(
        [
            ("marketplaceids", "marketplace_ids"),
            ("lastupdatedafter", "last_updated_after"),
            ("lastupdatedbefore", "last_updated_before"),
            ("orderstatus", "order_statuses"),
            ("seller_orderid", "seller_order_id"),
        ]
    )
    @next_token_action("ListOrders")
    def list_orders(
        self,
        marketplace_ids=None,
        created_after=None,
        created_before=None,
        last_updated_after=None,
        last_updated_before=None,
        order_statuses=None,
        fulfillment_channels=None,
        payment_methods=None,
        buyer_email=None,
        seller_order_id=None,
        max_results=None,
        tfm_shipment_statuses=None,
        easyship_statuses=None,
        next_token=None,
    ):
        """Returns orders created or updated during a time frame that you specify.

        Pass `next_token` to call "ListOrdersByNextToken" instead.

        Docs:
        https://docs.developer.amazonservices.com/en_US/orders-2013-09-01/Orders_ListOrders.html
        """
        pass

    def list_orders_by_next_token(self, token):
        """Alias for `list_orders(next_token=token)`

        Docs:
        https://docs.developer.amazonservices.com/en_US/orders-2013-09-01/Orders_ListOrdersByNextToken.html
        """
        pass

    def get_order(self, amazon_order_ids):
        """Returns orders based on the AmazonOrderId values that you specify.

        Docs:
        https://docs.developer.amazonservices.com/en_US/orders-2013-09-01/Orders_GetOrder.html
        """
        pass

    @next_token_action("ListOrderItems")
    def list_order_items(self, amazon_order_id=None, next_token=None):
        """Returns order items based on the AmazonOrderId that you specify.

        Pass `next_token` to call "ListOrderItemsByNextToken" instead.

        Docs:
        https://docs.developer.amazonservices.com/en_US/orders-2013-09-01/Orders_ListOrderItems.html
        """
        pass

    def list_order_items_by_next_token(self, token):
        """Alias for `list_order_items(next_token=token)`

        Docs:
        https://docs.developer.amazonservices.com/en_US/orders-2013-09-01/Orders_ListOrderItemsByNextToken.html
        """
        pass
