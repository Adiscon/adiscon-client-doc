:orphan:

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter or rsyslog) and errata_preview

   .. _err-2026-033-standard-only-structured-output:

   ERR-2026-033: Events with only standard properties may interrupt structured output
   ==================================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When an event carries only standard properties, for example a Heartbeat
   event, XML or JSON serialization can read an invalid property entry.

   Affected products
   -----------------

   The following released service builds are confirmed affected:

   - **WinSyslog:** ``26.11.0.778``, ``26.12.0.779``, and ``26.12.1.780``
   - **MonitorWare** **Agent:** ``26.11.0.693``, ``26.12.0.694``, and
     ``26.12.1.695``
   - **EventReporter:** ``26.11.0.613``, ``26.12.0.614``, and ``26.12.1.615``
   - **rsyslog Windows Agent:** ``26.11.0.357``, ``26.12.0.358``, and
     ``26.12.1.359``

   These are the affected releases confirmed so far. They do not establish the
   earliest affected release, and other versions may also be affected. Only
   configurations that use the feature described above are affected.

   Impact
   ------

   Certain event configurations may interrupt processing and prevent expected
   structured monitoring output.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if Heartbeat events or other events with only standard
   properties are written or forwarded in XML or JSON format.

   Workarounds
   -----------

   Temporarily route affected events to plain-text output instead of XML/JSON,
   restrict access to enabled SETP and other inter-agent receivers, and install
   a corrected build when available.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
