"""Utilities for working with XML documents, particularly those
that are returned in a majority of MWS responses.
"""

import re

import xmltodict

from mws.utils.collections import DotDict

# from mws.utils import DotDict
MWS_ENCODING = "iso-8859-1"
"""Amazon documents this as the encoding to expect in responses.
If it doesn't work, :shrug:, we'll have to wing it.
"""


def remove_xml_namespaces(data):
    """Return namespaces found in the XML `data`, in either str or bytes format."""
    pass


def mws_xml_to_dict(data, encoding=MWS_ENCODING, force_cdata=False, **kwargs):
    """Convert XML expected from MWS to a Python dict.
    Extracts namespaces and passes data into `xmltodict.parse`
    with some useful defaults:
        force_cdata
    """
    pass


def mws_xml_to_dotdict(data, encoding=MWS_ENCODING, result_key=None, force_cdata=False):
    """Convert XML expected from MWS to a DotDict object.
    first using `mws_xml_to_dict` for our default args to `xmltodict.parse`
    and then sending the res
    """
    pass
