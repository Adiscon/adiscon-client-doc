:orphan:

.. only:: (mwagent or eventreporter or rsyslog) and errata_preview

   .. _err-2026-042-eventlog-v1-concurrent-name-conversion:

   ERR-2026-042: Concurrent directory-name conversion may interrupt classic Event Log processing
   =============================================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When several Event Log Monitor V1 instances convert the same directory class
   identifier at the same time, one instance can use a name that another
   instance is replacing.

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

   Concurrent event processing may produce incorrect converted names or
   interrupt monitoring.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if several Event Log Monitor V1 instances run with
   directory class name conversion enabled.

   Workarounds
   -----------

   Reduce overlapping Event Log Monitor V1 instances or disable directory-name
   conversion where operationally acceptable, and install a corrected build
   when available. No complete configuration workaround has been verified.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
