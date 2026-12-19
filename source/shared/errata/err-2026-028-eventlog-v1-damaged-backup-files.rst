:orphan:

.. only:: (mwagent or eventreporter or rsyslog) and errata_preview

   .. _err-2026-028-eventlog-v1-damaged-backup-files:

   ERR-2026-028: Legacy event backup-file processing may interrupt collection on damaged files
   ===========================================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When Windows cannot open an event log backup file, the Event Log Monitor V1
   uses its own recovery reader. That reader does not sufficiently validate
   damaged records.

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

   Damaged or manipulated backup files may interrupt collection or cause
   invalid event content to be processed.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if the Event Log Monitor V1 is configured to read event log
   backup files.

   Workarounds
   -----------

   Restrict write access to configured event backup files and import only
   trusted files. Avoid damaged backup files until a fixed build is available;
   preserve originals for recovery using separately trusted tooling.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
