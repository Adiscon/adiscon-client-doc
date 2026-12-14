:orphan:

.. only:: (mwagent or rsyslog) and errata_preview

   .. _err-2026-024-w3c-long-field-names:

   ERR-2026-024: W3C log monitoring may stop when processing malformed field names
   ===============================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When the File Monitor reads W3C-format logs, a field list in the log header
   that contains an extremely long field name can corrupt service memory.

   Affected products
   -----------------

   The following released service builds are confirmed affected:

   - **MonitorWare** **Agent:** ``26.11.0.693``, ``26.12.0.694``, and
     ``26.12.1.695``
   - **rsyslog Windows Agent:** ``26.11.0.357``, ``26.12.0.358``, and
     ``26.12.1.359``

   These are the affected releases confirmed so far. They do not establish the
   earliest affected release, and other versions may also be affected. Only
   configurations that use the feature described above are affected.

   Impact
   ------

   Specially crafted monitored log metadata can cause memory corruption and
   interrupt monitoring.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if a File Monitor service reads W3C-format log files and
   untrusted processes or users can write to those files.

   Workarounds
   -----------

   Restrict write access to monitored W3C logs to trusted producers, or suspend
   affected W3C monitoring until a corrected build is available.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
