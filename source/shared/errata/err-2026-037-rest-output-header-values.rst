:orphan:

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter) and errata_preview

   .. _err-2026-037-rest-output-header-values:

   ERR-2026-037: Event values may alter REST request headers
   =========================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When REST Output expands event properties in custom headers or in the
   Content-Type, line breaks in that event data are kept. They can add further
   HTTP headers to the request.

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

   Untrusted event text can introduce additional request headers and alter how
   a receiving system handles submitted monitoring data.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if a REST Output action uses event property placeholders in
   its HTTP headers or Content-Type.

   Workarounds
   -----------

   Use fixed header values and Content-Type, or remove control characters from
   included properties until a corrected build is available. Retain source
   records through another trusted output if malformed events are rejected
   after updating.

   Corrected builds reject a request whose expanded header value contains a
   line break. Header lines that are separated in the configuration, including
   with the CRLF system property, remain supported.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
