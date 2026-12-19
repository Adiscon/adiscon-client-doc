:orphan:

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter or rsyslog) and errata_preview

   .. _err-2026-026-compute-status-variable-stall:

   ERR-2026-026: Compute Status Variable may stall message processing after rejected input
   =======================================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When Compute Status Variable rejects a negative or empty input value, it
   does not release an internal lock. Other workers that need the same
   configuration then wait indefinitely.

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

   Certain input values used by the action can stall subsequent message
   processing and delay collection or shutdown.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if a ruleset uses Compute Status Variable with a value that
   is derived from event data.

   Workarounds
   -----------

   Prevent negative or empty input values from reaching Compute Status
   Variable, or temporarily disable the affected action. Restrict untrusted
   input to rules that update its status variable until a corrected build is
   available.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
