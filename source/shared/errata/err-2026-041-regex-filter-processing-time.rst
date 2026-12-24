:orphan:

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter or rsyslog) and errata_preview

   .. _err-2026-041-regex-filter-processing-time:

   ERR-2026-041: Certain regex rule searches can delay event processing
   ====================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   A regular expression filter that searches long event text can take a very
   long time, even though each single matching attempt stays within its limit.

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

   Certain event content can consume disproportionate filter-processing time
   and delay other events.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if rules use unanchored regular expressions on event text
   from untrusted sources.

   Workarounds
   -----------

   Review expensive unanchored expressions and use anchored expressions or
   simpler comparisons where those preserve the intended matching rules.
   Restrict untrusted event sources until corrected builds are available.

   Corrected builds report a processing error for an event whose search exceeds
   the processing allowance instead of continuing indefinitely. Monitor
   processing-error diagnostics after updating and review the affected
   expressions.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
