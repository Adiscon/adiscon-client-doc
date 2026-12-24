:orphan:

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter) and errata_preview

   .. _err-2026-046-rest-oversized-responses:

   ERR-2026-046: Oversized HTTP responses may delay REST processing
   ================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   REST Output keeps only a limited part of each response. A destination that
   keeps sending response data beyond that limit holds the action until it
   stops sending.

   Affected products
   -----------------

   The following released service builds are confirmed affected:

   - **WinSyslog:** ``26.11.0.778``, ``26.12.0.779``, and ``26.12.1.780``
   - **MonitorWare** **Agent:** ``26.11.0.693``, ``26.12.0.694``, and
     ``26.12.1.695``
   - **EventReporter:** ``26.11.0.613``, ``26.12.0.614``, and ``26.12.1.615``

   These are the affected releases confirmed so far. They do not establish the
   earliest affected release, and other versions may also be affected. Only
   configurations that use the feature described above are affected.

   Impact
   ------

   A destination that continues returning excessive response data may hold
   processing resources and delay monitoring or shutdown progress.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if REST Output or Azure Blob Archive sends to destinations
   that you do not fully control.

   Workarounds
   -----------

   Use trusted destinations that bound response sizes; disable affected
   outbound actions where acceptable until a corrected build is available.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
