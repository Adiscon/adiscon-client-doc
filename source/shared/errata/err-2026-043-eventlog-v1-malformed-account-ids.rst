:orphan:

.. only:: (mwagent or eventreporter or rsyslog) and errata_preview

   .. _err-2026-043-eventlog-v1-malformed-account-ids:

   ERR-2026-043: Malformed account identifiers may increase memory use during classic Event Log processing
   =======================================================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When the Event Log Monitor V1 converts account identifiers (SIDs) to names,
   a malformed identifier leaves memory allocated.

   Affected products
   -----------------

   The following released service builds are confirmed affected:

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

   Repeated malformed account identifiers may cause cumulative memory growth
   and reduce monitoring availability during prolonged processing.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if the Event Log Monitor V1 has SID-to-account-name
   conversion enabled.

   Workarounds
   -----------

   Disable SID-to-account-name conversion where acceptable until a corrected
   build is available; original identifiers remain available without name
   conversion.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
