:orphan:

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter or rsyslog) and errata_preview

   .. _err-2026-039-out-of-range-event-dates:

   ERR-2026-039: Out-of-range event dates may interrupt timestamp processing
   =========================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   Event dates outside the range that Windows date formatting supports are not
   rejected before they are formatted. Such a date in received or imported data
   can stop processing.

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

   Invalid event dates may interrupt monitoring and logging, preventing
   expected event processing.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if the service receives or imports events whose dates can
   be set by untrusted senders.

   Workarounds
   -----------

   Restrict access to affected event inputs and avoid routing untrusted date
   values through affected timestamp processing until a corrected build is
   available.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
