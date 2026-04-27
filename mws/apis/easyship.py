"""Amazon EasyShip API.

As EasyShip is particular to India region, docs links in this module
should point to the "en_IN" version.
"""

from mws import MWS
from mws.utils.params import enumerate_keyed_param


def validate_package_update_details(package_update_details):
    """Raises error if the `package_update_details` is not valid.
    Otherwise, returns None implicitly.

    Used mainly in `EasyShip.update_scheduled_packages`.
    """
    pass


class EasyShip(MWS):
    """Amazon EasyShip API.

    Docs:
    https://docs.developer.amazonservices.com/en_IN/easy_ship/EasyShip_Overview.html
    """

    URI = "/EasyShip/2018-09-01"
    VERSION = "2018-09-01"
    NAMESPACE = "{https://mws.amazonservices.in/EasyShip/2018-09-01}"

    def list_pickup_slots(
        self,
        marketplace_id=None,
        amazon_order_id=None,
        package_width=0,
        package_height=0,
        package_length=0,
        package_dimensions_uom="cm",
        package_weight=0,
        package_weight_uom="g",
    ):
        """Returns time slots for Amazon Easy Ship package pickup,
        based on the package dimensions and package weight that the seller specifies.

        Docs:
        https://docs.developer.amazonservices.com/en_IN/easy_ship/EasyShip_ListPickupSlots.html
        """
        pass

    def create_scheduled_package(
        self,
        marketplace_id=None,
        amazon_order_id=None,
        package_width=0,
        package_height=0,
        package_length=0,
        package_dimensions_uom="cm",
        package_weight=0,
        package_weight_uom="g",
        slot_id=None,
        slot_start_time=None,
        slot_end_time=None,
        package_identifier=None,
    ):
        """Does several tasks:

        - Schedules an Amazon Easy Ship package pickup slot.
        - Marks the Amazon Easy Ship order status as "WaitingForPickup".
        - Generates a shipping label and an invoice.

        Docs:
        https://docs.developer.amazonservices.com/en_IN/easy_ship/EasyShip_CreateScheduledPackage.html
        """
        pass

    def update_scheduled_packages(
        self, marketplace_id=None, package_update_details=None
    ):
        """Updates the pickup slot of an existing scheduled package.

        Docs:
        https://docs.developer.amazonservices.com/en_IN/easy_ship/EasyShip_UpdateScheduledPackages.html
        """
        pass

    def get_scheduled_package(
        self, marketplace_id=None, amazon_order_id=None, package_id=None
    ):
        """Returns information about a scheduled package, including dimensions, weight,
        pickup slot information, invoice and item information, and status.

        Docs:
        https://docs.developer.amazonservices.com/en_IN/easy_ship/EasyShip_GetScheduledPackage.html
        """
        pass
