"""Amazon MWS Reports API."""

import datetime
import typing
from enum import Enum
from typing import List, Union

from mws import MWS, Marketplaces
from mws.decorators import next_token_action
from mws.models import reports as models

# DEPRECATIONS
from mws.utils.deprecation import kwargs_renamed_for_v11
from mws.utils.params import coerce_to_bool, enumerate_param, enumerate_params

DateType = Union["datetime.datetime", "datetime.date"]


def report_options_str(report_options: dict) -> str:
    """Given a set of `report_options` as a dict,
    converts those options to a URL-encoded string.

    Each key-value pair in the dict is presented as "key=value", which is then URL-encoded
    to, for instance, "key%3Dvalue". Key-value pairs are then joined with ";".

    See examples in the
    `ReportType_Enumeration docs <https://docs.developer.amazonservices.com/en_US/reports/Reports_ReportType.html>`_
    for details.
    """
    pass


class Reports(MWS):
    """Amazon MWS Reports API.

    `MWS Docs: Reports API Overview
    <https://docs.developer.amazonservices.com/en_US/reports/Reports_Overview.html>`_
    """

    URI = "/Reports/2009-01-01"
    ACCOUNT_TYPE = "Merchant"
    NEXT_TOKEN_OPERATIONS = [
        "GetReportRequestList",
        "GetReportList",
        "GetReportScheduleList",
    ]

    # Models attached to this API
    ReportType = models.ReportType
    ProcessingStatus = models.ProcessingStatus
    Schedule = models.Schedule

    @kwargs_renamed_for_v11([("marketplaceids", "marketplace_ids")])
    def request_report(
        self,
        report_type: Union[models.ReportType, str],
        start_date: DateType = None,
        end_date: DateType = None,
        marketplace_ids: List[Union[Marketplaces, str]] = None,
        report_options: dict = None,
    ):
        """Creates a report request and submits the request to Amazon MWS.

        `MWS Docs: RequestReport
        <https://docs.developer.amazonservices.com/en_US/reports/Reports_RequestReport.html>`_
        """
        pass

    @kwargs_renamed_for_v11(
        [
            ("requestids", "request_ids"),
            ("types", "report_types"),
            ("processingstatuses", "processing_statuses"),
            ("fromdate", "from_date"),
            ("todate", "to_date"),
        ]
    )
    @next_token_action("GetReportRequestList")
    def get_report_request_list(
        self,
        request_ids: List[str] = None,
        report_types: List[Union[models.ReportType, str]] = None,
        processing_statuses: List[Union[models.ProcessingStatus, str]] = None,
        max_count: int = None,
        from_date: DateType = None,
        to_date: DateType = None,
        next_token: str = None,
    ):
        """Returns a list of report requests that you can use
        to get the ReportRequestId for a report.

        Pass ``next_token`` with no other arguments to call the
        **GetReportRequestListByNextToken** operation, requesting the next page of results.

        `MWS Docs: GetReportRequestList
        <https://docs.developer.amazonservices.com/en_US/reports/Reports_GetReportRequestList.html>`_
        """
        pass

    def get_report_request_list_by_next_token(self, token: str):
        """Alias for ``get_report_request_list(next_token=token)``.

        `MWS Docs: GetReportRequestListByNextToken
        <https://docs.developer.amazonservices.com/en_US/reports/Reports_GetReportRequestListByNextToken.html>`_
        """
        pass

    @kwargs_renamed_for_v11(
        [
            ("processingstatuses", "processing_statuses"),
            ("fromdate", "from_date"),
            ("todate", "to_date"),
        ]
    )
    def get_report_request_count(
        self,
        report_types: List[Union[models.ReportType, str]] = None,
        processing_statuses: List[Union[models.ProcessingStatus, str]] = None,
        from_date: DateType = None,
        to_date: DateType = None,
    ):
        """Returns a count of report requests that have been submitted
        to Amazon MWS for processing.

        `MWS Docs: GetReportRequestCount
        <https://docs.developer.amazonservices.com/en_US/reports/Reports_GetReportRequestCount.html>`_
        """
        pass

    def cancel_report_requests(
        self,
        request_ids: List[str] = None,
        report_types: List[Union[models.ReportType, str]] = None,
        processing_statuses: List[Union[models.ProcessingStatus, str]] = None,
        from_date: DateType = None,
        to_date: DateType = None,
    ):
        """Cancels one or more report requests.

        `MWS Docs: CancelReportRequests
        <https://docs.developer.amazonservices.com/en_US/reports/Reports_CancelReportRequests.html>`_
        """
        pass

    @kwargs_renamed_for_v11(
        [
            ("requestids", "request_ids"),
            ("types", "report_types"),
            ("fromdate", "from_date"),
            ("todate", "to_date"),
        ]
    )
    @next_token_action("GetReportList")
    def get_report_list(
        self,
        request_ids: List[str] = None,
        max_count: int = None,
        report_types: List[Union[models.ReportType, str]] = None,
        acknowledged: bool = None,
        from_date: DateType = None,
        to_date: DateType = None,
        next_token: str = None,
    ):
        """Returns a list of reports that were created between fromdate and todate
        (defaults to previous 90 days if ommitted).

        Pass ``next_token`` with no other arguments to call the
        **GetReportListByNextToken** operation, requesting the next page of results.

        `MWS Docs: GetReportList
        <https://docs.developer.amazonservices.com/en_US/reports/Reports_GetReportList.html>`_
        """
        pass

    def get_report_list_by_next_token(self, token: str):
        """Alias for ``get_report_list(next_token=token)``.

        `MWS Docs: GetReportListByNextToken
        <https://docs.developer.amazonservices.com/en_US/reports/Reports_GetReportListByNextToken.html>`_
        """
        pass

    @kwargs_renamed_for_v11([("fromdate", "from_date"), ("todate", "to_date")])
    def get_report_count(
        self,
        report_types: List[Union[models.ReportType, str]] = None,
        acknowledged: bool = None,
        from_date: DateType = None,
        to_date: DateType = None,
    ):
        """Returns a count of the reports, created in the previous 90 days,
        with a status of _DONE_ and that are available for download.

        `MWS Docs: GetReportCount
        <https://docs.developer.amazonservices.com/en_US/reports/Reports_GetReportCount.html>`_
        """
        pass

    def get_report(self, report_id: str):
        """Returns the contents of a report and the Content-MD5 header for the returned report body.

        `MWS Docs: GetReport
        <https://docs.developer.amazonservices.com/en_US/reports/Reports_GetReport.html>`_
        """
        pass

    def manage_report_schedule(
        self,
        report_type: models.ReportType,
        schedule: models.Schedule,
        schedule_date: DateType = None,
    ):
        """Creates, updates, or deletes a report request schedule for a specified report type.

        `MWS Docs: ManageReportSchedule
        <https://docs.developer.amazonservices.com/en_US/reports/Reports_ManageReportSchedule.html>`_
        """
        pass

    @kwargs_renamed_for_v11([("types", "report_types")])
    @next_token_action("GetReportScheduleList")
    def get_report_schedule_list(
        self,
        report_types: List[Union[models.ReportType, str]] = None,
        next_token: str = None,
    ):
        """Returns a list of order report requests that are scheduled
        to be submitted to Amazon MWS for processing.

        Pass ``next_token`` with no other arguments to call the
        **GetReportScheduleListByNextToken** operation, requesting the next page of results.

        `MWS Docs: GetReportScheduleList
        <https://docs.developer.amazonservices.com/en_US/reports/Reports_GetReportScheduleList.html>`_
        """
        pass

    def get_report_schedule_list_by_next_token(self, token: str):
        """Alias for ``get_report_schedule_list(next_token=token)``.

        `MWS Docs: GetReportScheduleListByNextToken
        <https://docs.developer.amazonservices.com/en_US/reports/Reports_GetReportScheduleListByNextToken.html>`_
        """
        pass

    @kwargs_renamed_for_v11([("types", "report_types")])
    def get_report_schedule_count(
        self,
        report_types: List[Union[models.ReportType, str]] = None,
    ):
        """Returns a count of order report requests that are scheduled to be submitted to Amazon MWS.

        `MWS Docs: GetReportScheduleCount
        <https://docs.developer.amazonservices.com/en_US/reports/Reports_GetReportScheduleCount.html>`_
        """
        pass

    def update_report_acknowledgements(
        self,
        report_ids: List[str] = None,
        acknowledged: bool = None,
    ):
        """Updates the acknowledged status of one or more reports.

        `MWS Docs: UpdateReportAcknowledgements
        <https://docs.developer.amazonservices.com/en_US/reports/Reports_UpdateReportAcknowledgements.html>`_
        """
        pass
