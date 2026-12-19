:orphan:

.. only:: (winsyslog or winsyslog_j or mwagent) and errata_preview

   .. _err-2026-038-setp-many-fields:

   ERR-2026-038: Large events can delay SETP event processing
   ==========================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When the SETP Server receives an event with a very large number of distinct
   fields, building the event takes disproportionate time before it is queued.

   Affected products
   -----------------

   The following released service builds are confirmed affected:

   - **WinSyslog:** ``26.11.0.778``, ``26.12.0.779``, and ``26.12.1.780``
   - **MonitorWare** **Agent:** ``26.11.0.693``, ``26.12.0.694``, and
     ``26.12.1.695``

   These are the affected releases confirmed so far. They do not establish the
   earliest affected release, and other versions may also be affected. Only
   configurations that use the feature described above are affected.

   Impact
   ------

   An accepted event with many distinct fields can consume disproportionate
   processing time and delay incoming events.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if a SETP Server is enabled.

   Workarounds
   -----------

   Restrict listener access to trusted senders and have those senders limit
   event field counts; disable unused listeners until a corrected build is
   available.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
